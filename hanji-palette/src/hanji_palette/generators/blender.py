"""Generate Blender 5.3 interface theme presets (light and dark) from the hanji palette.

A preset is an XML file read by Blender's preset loader (rna_xml). Its element names
are Blender's RNA names, so the tree below mirrors Blender's own theme structure. The
presets set every colour except the bone colour sets, which keep Blender's values.
Unset attributes take Blender's defaults once the default theme is reset.
"""

# Colour attributes stored with three components (no alpha), per Blender struct type.
# Every other colour attribute has four components.
_RGB = {
    "ThemeWidgetColors": {"text", "text_sel"},
    "ThemeWidgetStateColors": {
        "inner_anim", "inner_anim_sel", "inner_changed", "inner_changed_sel",
        "inner_driven", "inner_driven_sel", "inner_key", "inner_key_sel",
        "inner_overridden", "inner_overridden_sel",
    },
    "ThemeUserInterface": {
        "axis_w", "axis_x", "axis_y", "axis_z", "editor_border", "gizmo_a", "gizmo_b",
        "gizmo_hi", "gizmo_primary", "gizmo_secondary", "gizmo_view_align", "panel_text",
        "panel_title", "transparent_checker_primary", "transparent_checker_secondary",
        "widget_text_cursor",
    },
    "ThemeRegionsChannels": {"back", "text", "text_selected"},
    "ThemeRegionsScrubbing": {"text"},
    "ThemeCommonAnim": {
        "keyframe", "keyframe_breakdown", "keyframe_breakdown_selected", "keyframe_extreme",
        "keyframe_extreme_selected", "keyframe_generated", "keyframe_generated_selected",
        "keyframe_jitter", "keyframe_jitter_selected", "keyframe_moving_hold",
        "keyframe_moving_hold_selected", "keyframe_selected",
    },
    "ThemeCommonCurves": {
        "handle_align", "handle_auto", "handle_auto_clamped", "handle_free", "handle_sel_align",
        "handle_sel_auto", "handle_sel_auto_clamped", "handle_sel_free", "handle_sel_vect",
        "handle_vect", "handle_vertex", "handle_vertex_select",
    },
    "ThemeGradientColors": {"gradient", "high_gradient"},
    "ThemeSpaceGradient": {"text", "text_hi"},
    "ThemeSpaceGeneric": {"back", "text", "text_hi"},
    "ThemeView3D": {
        "after_current_frame", "before_current_frame", "bevel", "bone_pose", "bone_pose_active",
        "bone_solid", "bundle_solid", "camera", "camera_passepartout", "camera_path", "crease",
        "edge_mode_select", "edge_select", "empty", "extra_edge_angle", "extra_edge_len",
        "extra_face_angle", "extra_face_area", "gp_vertex", "gp_vertex_select", "normal",
        "nurb_sel_uline", "nurb_sel_vline", "nurb_uline", "nurb_vline", "object_active",
        "object_selected", "seam", "sharp", "skin_root", "speaker", "split_normal",
        "text_grease_pencil", "transform", "vertex", "vertex_normal", "vertex_select",
        "vertex_unreferenced", "view_overlay", "wire", "wire_edit",
    },
    "ThemeGraphEditor": {"grid", "vertex", "vertex_active", "vertex_select"},
    "ThemeNLAEditor": {
        "grid", "meta_strips", "meta_strips_selected", "sound_strips", "sound_strips_selected",
        "strips", "strips_selected", "transition_strips", "transition_strips_selected", "tweak",
        "tweak_duplicate",
    },
    "ThemeDopeSheet": {"grid"},
    "ThemeImageEditor": {"edge_select", "metadatabg", "metadatatext", "vertex", "vertex_select", "wire_edit"},
    "ThemeSequenceEditor": {
        "active_strip", "audio_strip", "color_strip", "effect_strip", "grid", "image_strip",
        "mask_strip", "meta_strip", "metadatabg", "metadatatext", "movie_strip", "movieclip_strip",
        "preview_back", "scene_strip", "selected_strip", "text_strip", "transition_strip",
    },
    "ThemeProperties": {"match"},
    "ThemeTextEditor": {
        "cursor", "line_numbers", "line_numbers_background", "selected_text", "syntax_builtin",
        "syntax_comment", "syntax_numbers", "syntax_preprocessor", "syntax_reserved",
        "syntax_special", "syntax_string", "syntax_symbols",
    },
    "ThemeNodeEditor": {
        "attribute_node", "color_node", "converter_node", "distor_node", "filter_node",
        "geometry_node", "grid", "group_node", "group_socket_node", "input_node", "matte_node",
        "node_active", "node_selected", "output_node", "script_node", "shader_node",
        "texture_node", "vector_node", "wire_inner",
    },
    "ThemeOutliner": {"active", "active_object", "match", "selected_highlight", "selected_object"},
    "ThemeInfo": {
        "info_debug_text", "info_error_text", "info_info_text", "info_operator_text",
        "info_property_text", "info_selected", "info_selected_text", "info_warning_text",
    },
    "ThemePreferences": {"match"},
    "ThemeConsole": {"cursor", "line_error", "line_info", "line_input", "line_output"},
    "ThemeClipEditor": {
        "active_marker", "disabled_marker", "locked_marker", "marker", "marker_outline",
        "metadatabg", "metadatatext", "path_after", "path_before", "path_keyframe_after",
        "path_keyframe_before", "selected_marker",
    },
    "ThemeCollectionColor": {"color"},
    "ThemeStripColor": {"color"},
}


def _wcol(outline, outline_sel, inner, inner_sel, item, text, text_sel):
    return {
        "outline": outline, "outline_sel": outline_sel, "inner": inner,
        "inner_sel": inner_sel, "item": item, "text": text, "text_sel": text_sel,
    }


_SPACE = {"back": "bg", "header": "bg_dim", "text": "fg_dim", "text_hi": "fg"}

_WIDGETS = {
    "wcol_regular": _wcol("border", "fg_subtle", "bg_alt", "selection", "blue_dim", "fg", "fg"),
    "wcol_tool": _wcol("border", "fg_subtle", "bg_alt", "selection", "blue_dim", "fg", "fg"),
    "wcol_toolbar_item": _wcol("border", "fg_subtle", "bg_dim", "selection", "blue_dim", "fg", "fg"),
    "wcol_radio": _wcol("border", "fg_subtle", "bg_alt", "selection", "blue_dim", "fg", "fg"),
    "wcol_text": _wcol("border", "fg_subtle", "bg_dim", "selection", "blue_dim", "fg", "fg"),
    "wcol_option": _wcol("border", "fg_subtle", "bg_dim", "selection", "blue_dim", "fg", "fg"),
    "wcol_toggle": _wcol("border", "fg_subtle", "bg_alt", "selection", "blue_dim", "fg", "fg"),
    "wcol_num": _wcol("border", "fg_subtle", "bg_alt", "selection", "blue_dim", "fg", "fg"),
    "wcol_numslider": _wcol("border", "fg_subtle", "bg_alt", "selection", "blue_dim", "fg", "fg"),
    "wcol_box": _wcol("border", "fg_subtle", "bg_dim", "selection", "blue_dim", "fg", "fg"),
    "wcol_curve": _wcol("border", "fg_subtle", "bg_alt", "selection", "blue_dim", "fg", "fg"),
    "wcol_menu": _wcol("border", "fg_subtle", "bg_dim", "selection", "blue_dim", "fg", "fg"),
    "wcol_pulldown": _wcol("border", "fg_subtle", "bg_alt", "selection", "blue_dim", "fg", "fg"),
    "wcol_menu_back": _wcol("border", "fg_subtle", "bg", "selection", "blue_dim", "fg", "fg"),
    "wcol_pie_menu": _wcol("border", "fg_subtle", "bg", "selection", "blue_dim", "fg", "fg"),
    "wcol_tooltip": _wcol("border", "fg_subtle", "bg_alt", "selection", "blue_dim", "fg", "fg"),
    "wcol_menu_item": _wcol("border", "fg_subtle", "bg_dim", "selection", "blue_dim", "fg", "fg"),
    "wcol_scroll": _wcol("border", "fg_subtle", "bg_dim", "bg_hl", "fg_muted", "fg", "fg"),
    "wcol_progress": _wcol("border", "fg_subtle", "bg_alt", "bg_hl", "blue_dim", "fg", "fg"),
    "wcol_list_item": _wcol("border", "fg_subtle", "bg_dim", "selection", "blue_dim", "fg", "fg"),
    "wcol_tab": _wcol("border", "fg_subtle", "bg_dim", "bg", "blue", "fg_dim", "fg"),
}

_UI = {
    "widget_emboss": "border", "link": "blue", "editor_border": "border",
    "editor_outline": "border", "editor_outline_active": "fg_muted",
    "widget_text_cursor": "cursor", "panel_header": "bg_alt", "panel_title": "fg",
    "panel_text": "fg_dim", "panel_back": "bg_dim", "panel_sub_back": "bg_alt",
    "panel_outline": "border", "panel_active": "selection",
    "transparent_checker_primary": "bg_deep", "transparent_checker_secondary": "bg",
    "axis_x": "red", "axis_y": "green", "axis_z": "blue", "axis_w": "magenta",
    "gizmo_hi": "fg", "gizmo_primary": "orange", "gizmo_secondary": "cyan",
    "gizmo_view_align": "fg_dim", "gizmo_a": "green", "gizmo_b": "red",
    "icon_scene": "fg", "icon_collection": "fg_dim", "icon_object": "orange",
    "icon_object_data": "cyan", "icon_modifier": "blue_bright", "icon_shading": "red",
    "icon_folder": "yellow", "icon_autokey": "red_dim",
}

_VIEW3D = {
    "grid": "bg_hl", "grid_major": "bg_overlay", "clipping_border_3d": "fg_muted",
    "wire": "fg_subtle", "wire_edit": "fg_dim", "gp_wire_edit": "magenta",
    "gp_vertex": "fg_subtle", "gp_vertex_select": "orange", "text_grease_pencil": "fg",
    "object_selected": "orange", "object_active": "orange_bright", "camera": "fg_subtle",
    "empty": "fg_subtle", "light": "yellow", "speaker": "magenta", "vertex": "fg",
    "vertex_select": "orange", "edge_select": "orange", "edge_mode_select": "orange_bright",
    "face": "bg_overlay", "face_select": "orange_dim", "face_mode_select": "orange",
    "face_back": "magenta", "face_front": "blue", "bevel": "green", "seam": "red",
    "sharp": "cyan", "crease": "magenta", "freestyle": "green", "extra_edge_len": "blue",
    "extra_edge_angle": "cyan", "extra_face_angle": "yellow", "extra_face_area": "magenta",
    "editmesh_active": "fg", "normal": "blue", "vertex_normal": "cyan",
    "split_normal": "magenta", "vertex_unreferenced": "red", "face_retopology": "orange_dim",
    "nurb_uline": "green", "nurb_vline": "blue", "nurb_sel_uline": "green_bright",
    "nurb_sel_vline": "blue_bright", "bone_pose": "cyan_dim", "bone_pose_active": "cyan_bright",
    "bone_solid": "fg_muted", "bone_locked_weight": "red", "before_current_frame": "fg_muted",
    "after_current_frame": "fg_subtle", "bundle_solid": "blue", "camera_path": "fg_subtle",
    "camera_passepartout": "bg_overlay", "skin_root": "orange", "view_overlay": "fg",
    "transform": "orange",
}

_SEQUENCER = {
    "grid": "bg_hl", "movie_strip": "blue_dim", "movieclip_strip": "blue",
    "image_strip": "magenta_dim", "scene_strip": "green_dim", "audio_strip": "cyan_dim",
    "effect_strip": "orange_dim", "transition_strip": "yellow_dim", "color_strip": "fg_muted",
    "meta_strip": "cyan", "mask_strip": "red", "text_strip": "orange",
    "active_strip": "orange_bright", "selected_strip": "orange", "keyframe_border": "fg_subtle",
    "keyframe_border_selected": "orange", "preview_back": "bg_deep", "metadatabg": "bg_deep",
    "metadatatext": "fg", "row_alternate": "bg_alt", "text_strip_cursor": "fg",
    "selected_text": "selection",
}

_NODES = {
    "grid": "bg_hl", "node_outline": "border", "node_selected": "orange",
    "node_active": "orange_bright", "wire": "fg_subtle", "wire_inner": "fg_muted",
    "wire_select": "orange", "node_backdrop": "bg_alt", "converter_node": "cyan",
    "color_node": "magenta", "group_node": "blue", "group_socket_node": "blue_bright",
    "frame_node": "bg_overlay", "matte_node": "fg_muted", "distor_node": "magenta_bright",
    "input_node": "green", "output_node": "red", "filter_node": "blue", "vector_node": "magenta_dim",
    "texture_node": "orange", "shader_node": "green", "script_node": "orange_dim",
    "geometry_node": "green_bright", "attribute_node": "cyan_bright", "simulation_zone": "orange",
    "repeat_zone": "blue", "foreach_geometry_element_zone": "magenta", "closure_zone": "yellow",
}

# Each entry: (element chain, attribute roles). Element chains are (element, struct) pairs.
_TREE = [
    ((("user_interface", "ThemeUserInterface"),), _UI),
    *[((("user_interface", "ThemeUserInterface"), (name, "ThemeWidgetColors")), roles)
      for name, roles in _WIDGETS.items() if name != "wcol_state"],
    ((("user_interface", "ThemeUserInterface"), ("wcol_state", "ThemeWidgetStateColors")), {
        "error": "red", "warning": "orange", "info": "blue", "success": "green",
        "inner_anim": "green", "inner_anim_sel": "green_bright",
        "inner_key": "yellow", "inner_key_sel": "yellow_bright",
        "inner_driven": "magenta", "inner_driven_sel": "magenta_bright",
        "inner_overridden": "cyan", "inner_overridden_sel": "cyan_bright",
        "inner_changed": "orange", "inner_changed_sel": "orange_bright",
    }),
    ((("regions", "ThemeRegions"), ("asset_shelf", "ThemeRegionsAssetShelf")),
     {"back": "bg", "header_back": "bg_dim"}),
    ((("regions", "ThemeRegions"), ("channels", "ThemeRegionsChannels")),
     {"back": "bg_dim", "text": "fg_dim", "text_selected": "fg"}),
    ((("regions", "ThemeRegions"), ("scrubbing", "ThemeRegionsScrubbing")),
     {"back": "bg_dim", "text": "fg_dim", "time_marker": "fg_subtle", "time_marker_selected": "blue"}),
    ((("regions", "ThemeRegions"), ("sidebars", "ThemeRegionsSidebars")),
     {"back": "bg_dim", "tab_back": "bg_alt"}),
    ((("common", "ThemeCommon"), ("anim", "ThemeCommonAnim")), {
        "playhead": "red", "preview_range": "bg_hl", "scene_strip_range": "cyan_dim",
        "channels": "bg_dim", "channels_sub": "bg_alt", "channel_group": "cyan_dim",
        "channel_group_active": "cyan", "channel": "bg_alt", "channel_selected": "selection",
        "keyframe": "fg_subtle", "keyframe_selected": "orange", "keyframe_extreme": "red",
        "keyframe_extreme_selected": "red_bright", "keyframe_breakdown": "cyan",
        "keyframe_breakdown_selected": "cyan_bright", "keyframe_jitter": "green",
        "keyframe_jitter_selected": "green_bright", "keyframe_moving_hold": "fg_muted",
        "keyframe_moving_hold_selected": "fg_dim", "keyframe_generated": "magenta",
        "keyframe_generated_selected": "magenta_bright", "long_key": "bg_hl",
        "long_key_selected": "selection",
    }),
    ((("common", "ThemeCommon"), ("curves", "ThemeCommonCurves")), {
        "handle_free": "red", "handle_sel_free": "red_bright", "handle_auto": "yellow",
        "handle_sel_auto": "yellow_bright", "handle_vect": "green",
        "handle_sel_vect": "green_bright", "handle_align": "magenta",
        "handle_sel_align": "magenta_bright", "handle_auto_clamped": "orange",
        "handle_sel_auto_clamped": "orange_bright", "handle_vertex": "fg",
        "handle_vertex_select": "orange",
    }),
    ((("view_3d", "ThemeView3D"),), _VIEW3D),
    ((("view_3d", "ThemeView3D"), ("space", "ThemeSpaceGradient")), {
        "header": "bg_dim", "text": "fg_dim", "text_hi": "fg",
    }),
    ((("view_3d", "ThemeView3D"), ("space", "ThemeSpaceGradient"), ("gradients", "ThemeGradientColors")),
     {"high_gradient": "bg", "gradient": "bg_dim"}),
    ((("graph_editor", "ThemeGraphEditor"),), {
        "grid": "bg_hl", "vertex": "fg_subtle", "vertex_select": "orange", "vertex_active": "orange_bright",
    }),
    ((("file_browser", "ThemeFileBrowser"),), {"row_alternate": "bg_alt"}),
    ((("nla_editor", "ThemeNLAEditor"),), {
        "grid": "bg_hl", "active_action": "blue", "active_action_unset": "fg_muted",
        "strips": "green", "strips_selected": "green_bright", "transition_strips": "blue_dim",
        "transition_strips_selected": "blue_bright", "meta_strips": "magenta",
        "meta_strips_selected": "magenta_bright", "sound_strips": "cyan_dim",
        "sound_strips_selected": "cyan_bright", "tweak": "yellow", "tweak_duplicate": "orange",
        "keyframe_border": "fg_subtle", "keyframe_border_selected": "orange",
    }),
    ((("dopesheet_editor", "ThemeDopeSheet"),), {
        "grid": "bg_hl", "keyframe_border": "fg_subtle", "keyframe_border_selected": "orange",
        "summary": "fg_muted", "anim_interpolation_linear": "cyan",
        "anim_interpolation_constant": "red", "anim_interpolation_other": "green",
        "simulated_frames": "magenta",
    }),
    ((("image_editor", "ThemeImageEditor"),), {
        "grid": "bg_hl", "vertex": "fg", "vertex_select": "orange", "face": "bg_overlay",
        "face_select": "orange", "face_mode_select": "orange_bright", "editmesh_active": "fg",
        "wire_edit": "orange", "edge_select": "orange", "scope_back": "bg_dim",
        "preview_stitch_face": "blue_dim", "preview_stitch_edge": "blue",
        "preview_stitch_vert": "blue_bright", "preview_stitch_stitchable": "green",
        "preview_stitch_unstitchable": "red", "preview_stitch_active": "orange",
        "uv_shadow": "bg_overlay", "metadatabg": "bg_deep", "metadatatext": "fg",
    }),
    ((("sequence_editor", "ThemeSequenceEditor"),), _SEQUENCER),
    ((("properties", "ThemeProperties"),), {"match": "orange"}),
    ((("text_editor", "ThemeTextEditor"),), {
        "line_numbers": "fg_muted", "line_numbers_background": "bg_dim", "selected_text": "selection",
        "cursor": "cursor", "syntax_builtin": "blue_bright", "syntax_symbols": "fg_subtle",
        "syntax_special": "magenta", "syntax_preprocessor": "orange", "syntax_reserved": "blue",
        "syntax_comment": "comment", "syntax_string": "green", "syntax_numbers": "orange",
    }),
    ((("node_editor", "ThemeNodeEditor"),), _NODES),
    ((("outliner", "ThemeOutliner"),), {
        "match": "orange", "selected_highlight": "bg_hl", "active": "selection",
        "selected_object": "orange_dim", "active_object": "selection", "edited_object": "orange",
        "row_alternate": "bg_alt",
    }),
    ((("info", "ThemeInfo"),), {
        "info_selected": "selection", "info_selected_text": "fg", "info_error_text": "red",
        "info_warning_text": "orange", "info_info_text": "blue", "info_debug": "bg_dim",
        "info_debug_text": "fg_muted", "info_property": "bg_alt", "info_property_text": "cyan",
        "info_operator": "bg_alt", "info_operator_text": "green",
    }),
    ((("preferences", "ThemePreferences"),), {"match": "orange"}),
    ((("console", "ThemeConsole"),), {
        "line_output": "fg_dim", "line_input": "fg", "line_info": "green", "line_error": "red",
        "cursor": "cursor", "select": "selection",
    }),
    ((("clip_editor", "ThemeClipEditor"),), {
        "grid": "bg_hl", "marker_outline": "border", "marker": "red", "active_marker": "red_bright",
        "selected_marker": "orange", "disabled_marker": "fg_muted", "locked_marker": "fg_subtle",
        "path_before": "red", "path_after": "blue", "path_keyframe_before": "red_bright",
        "path_keyframe_after": "blue_bright", "metadatabg": "bg_deep", "metadatatext": "fg",
    }),
    ((("spreadsheet", "ThemeSpreadsheet"),), {"row_alternate": "bg_alt"}),
]

# Every space editor has the same four attributes (back, header, text, text_hi) under
# its own element, so they are written once here. Editors with extra colours also have
# their own entry in _TREE.
_SPACE_EDITORS = {
    "graph_editor": "ThemeGraphEditor", "file_browser": "ThemeFileBrowser",
    "nla_editor": "ThemeNLAEditor", "dopesheet_editor": "ThemeDopeSheet",
    "image_editor": "ThemeImageEditor", "sequence_editor": "ThemeSequenceEditor",
    "properties": "ThemeProperties", "text_editor": "ThemeTextEditor",
    "node_editor": "ThemeNodeEditor", "outliner": "ThemeOutliner", "info": "ThemeInfo",
    "preferences": "ThemePreferences", "console": "ThemeConsole", "clip_editor": "ThemeClipEditor",
    "topbar": "ThemeTopBar", "statusbar": "ThemeStatusBar", "spreadsheet": "ThemeSpreadsheet",
}

_LISTS = [
    ("collection_color", "ThemeCollectionColor",
     ["red", "orange", "yellow", "green", "blue", "magenta", "magenta_bright", "orange_dim"]),
    ("strip_color", "ThemeStripColor",
     ["red", "orange", "yellow", "green", "cyan", "blue", "magenta", "magenta_bright", "orange_dim"]),
]


def _space_entries():
    return [(((editor, struct), ("space", "ThemeSpaceGeneric")), _SPACE)
            for editor, struct in _SPACE_EDITORS.items()]


def _entries():
    return _TREE + _space_entries()


class _Node:
    def __init__(self, elem, struct):
        self.elem = elem
        self.struct = struct
        self.attrs = {}
        self.children = {}


def _build(palette_roles):
    """Nested tree: element name -> node, holding the attribute values to write."""
    root = {}
    for chain, roles in _entries():
        level = root
        node = None
        for elem, struct in chain:
            node = level.setdefault(elem, _Node(elem, struct))
            level = node.children
        node.attrs.update({attr: palette_roles(role) for attr, role in roles.items()})
    return root


def _hex(value: str, rgb: bool) -> str:
    h = value.lstrip("#").lower()
    return f"#{h}" if rgb else f"#{h}ff"


def _attr_lines(struct, attrs, indent):
    rgb = _RGB.get(struct, set())
    return [f'{indent}{attr}="{_hex(value, attr in rgb)}"' for attr, value in attrs.items()]


def _emit(lines, node, depth):
    ind = "  " * depth
    lines.append(f"{ind}<{node.elem}>")
    if node.attrs:
        lines.append(f"{ind}  <{node.struct}")
        lines.extend(_attr_lines(node.struct, node.attrs, ind + "    "))
        lines.append(f"{ind}    >")
    else:
        lines.append(f"{ind}  <{node.struct}>")
    for child in node.children.values():
        _emit(lines, child, depth + 2)
    lines.append(f"{ind}  </{node.struct}>")
    lines.append(f"{ind}</{node.elem}>")


def _emit_list(lines, elem, struct, values, palette_roles, depth):
    ind = "  " * depth
    lines.append(f"{ind}<{elem}>")
    for value in values:
        hex_colour = palette_roles(value)
        lines.append(f'{ind}  <{struct} color="{_hex(hex_colour, True)}"/>')
    lines.append(f"{ind}</{elem}>")


def generate_blender(palette: dict, theme: str) -> str:
    """Generate a Blender interface theme preset as an XML document."""
    t = palette[theme]
    name = "Hanji Dark" if theme == "dark" else "Hanji Light"

    def palette_roles(role):
        return t[role]

    root = _build(palette_roles)
    lines = ["<bpy>", "  <Theme>"]
    for node in root.values():
        _emit(lines, node, 2)
    for elem, struct, values in _LISTS:
        _emit_list(lines, elem, struct, values, palette_roles, 2)
    lines += ["  </Theme>", "  <ThemeStyle>", "  </ThemeStyle>", "</bpy>", ""]
    return "\n".join(lines)
