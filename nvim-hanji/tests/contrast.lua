-- WCAG AA contrast regression check for Neovim highlight groups (dark and light).
-- Run from the repository root:
--   nvim --headless --clean -l nvim-hanji/tests/contrast.lua
local root = vim.fn.fnamemodify(debug.getinfo(1, "S").source:sub(2), ":p:h:h")
vim.opt.rtp:append(root)

local function lum(hex)
  local r = tonumber(hex:sub(2, 3), 16) / 255
  local g = tonumber(hex:sub(4, 5), 16) / 255
  local b = tonumber(hex:sub(6, 7), 16) / 255
  local function lin(c)
    return c <= 0.04045 and c / 12.92 or ((c + 0.055) / 1.055) ^ 2.4
  end
  return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)
end

local function contrast_ratio(a, b)
  local l1, l2 = lum(a), lum(b)
  if l1 < l2 then
    l1, l2 = l2, l1
  end
  return (l1 + 0.05) / (l2 + 0.05)
end

local groups = {
  -- Core syntax & treesitter
  "Comment", "Constant", "String", "Number", "Function", "Keyword", "Operator",
  "PreProc", "Include", "Define", "Macro", "PreCondit", "Type", "Error", "Todo",
  "@keyword", "@keyword.import", "@keyword.return", "@keyword.directive",
  "@function", "@function.builtin", "@function.macro",
  "@string", "@string.special", "@type", "@type.builtin",
  "@constant", "@constant.builtin", "@module", "@namespace", "@attribute",
  -- Editor UI & search
  "Title", "MatchParen", "Search", "IncSearch", "CurSearch", "Substitute",
  -- Diagnostics
  "DiagnosticError", "DiagnosticWarn", "DiagnosticInfo", "DiagnosticHint", "DiagnosticOk",
  -- Plugin accents previously caught using *_dim fills in dark mode
  "IblScope", "SnacksIndentScope", "MiniIndentscopeSymbol",
  "LazyReasonImport", "LazyReasonRequire",
  "CmpItemKindModule", "NavicIconsModule", "NavicIconsNamespace", "NavicIconsPackage",
}

local hanji = require("hanji")
local palette = require("hanji.palette")
local failures = 0

for _, mode in ipairs({ "dark", "light" }) do
  hanji.setup({ theme = mode, compile = false, transparent = false })
  hanji.load()
  local c = palette[mode]
  for _, name in ipairs(groups) do
    local hl = vim.api.nvim_get_hl(0, { name = name, link = false })
    local fg = hl.fg and string.format("#%06X", hl.fg) or c.fg
    local bg = hl.bg and string.format("#%06X", hl.bg) or nil
    if bg then
      local ratio = contrast_ratio(fg, bg)
      if ratio < 4.5 then
        failures = failures + 1
        io.stderr:write(string.format("FAIL: %s %s %s on %s = %.2f\n", mode, name, fg, bg, ratio))
      end
    else
      for _, surf in ipairs({ "bg", "bg_dim" }) do
        local ratio = contrast_ratio(fg, c[surf])
        if ratio < 4.5 then
          failures = failures + 1
          io.stderr:write(string.format(
            "FAIL: %s %s %s on %s(%s) = %.2f\n", mode, name, fg, surf, c[surf], ratio
          ))
        end
      end
    end
  end
end

io.stdout:write(failures == 0 and "PASS contrast\n" or "")
os.exit(failures == 0 and 0 or 1)
