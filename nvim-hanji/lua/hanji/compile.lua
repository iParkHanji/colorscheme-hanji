local M = {}

local cache_dir = vim.fn.stdpath("state") .. "/hanji"
local source_dir = vim.fn.fnamemodify(debug.getinfo(1, "S").source:sub(2), ":p:h")
local uv = vim.uv or vim.loop

-- The cache file name carries a key made of the theme, the options that change
-- highlights, and the size and time of every plugin source file. Changing an
-- option or updating the plugin therefore never loads stale highlights.
function M.key(theme, config)
  local files = {}
  for _, file in ipairs(vim.fn.globpath(source_dir, "**/*.lua", false, true)) do
    local st = uv.fs_stat(file)
    if st then
      table.insert(files, string.format("%s:%d:%d.%d", file, st.size, st.mtime.sec, st.mtime.nsec))
    end
  end
  table.sort(files)
  local transparent = config ~= nil and config.transparent == true
  local parts = { theme, "transparent=" .. tostring(transparent), unpack(files) }
  return vim.fn.sha256(table.concat(parts, "\n")):sub(1, 16)
end

function M.cache_path(theme, config)
  return cache_dir .. "/" .. theme .. "_" .. M.key(theme, config) .. ".lua"
end

function M.compile(theme, highlights, config)
  vim.fn.mkdir(cache_dir, "p")
  -- Drop older caches for this theme so stale files do not pile up.
  for _, old in ipairs(vim.fn.glob(cache_dir .. "/" .. theme .. "_*.lua", false, true)) do
    os.remove(old)
  end
  local path = M.cache_path(theme, config)
  local lines = { "return {" }
  for group, attrs in pairs(highlights) do
    local parts = {}
    for k, v in pairs(attrs) do
      if type(v) == "string" then
        table.insert(parts, string.format("[%q]=%q", k, v))
      elseif type(v) == "boolean" then
        table.insert(parts, string.format("[%q]=%s", k, tostring(v)))
      end
    end
    table.insert(lines, string.format("  [%q]={%s},", group, table.concat(parts, ",")))
  end
  table.insert(lines, "}")

  local f = io.open(path, "w")
  if f then
    f:write(table.concat(lines, "\n"))
    f:close()
    -- Compile to bytecode for faster loading
    local chunk = loadfile(path)
    if chunk then
      local bytecode = string.dump(chunk)
      f = io.open(path, "wb")
      if f then
        f:write(bytecode)
        f:close()
      end
    end
  end
end

function M.load(theme, config)
  local path = M.cache_path(theme, config)
  local f = io.open(path, "r")
  if not f then
    return nil
  end
  f:close()
  local ok, data = pcall(dofile, path)
  if ok and type(data) == "table" then
    return data
  end
  return nil
end

function M.clean()
  vim.fn.delete(cache_dir, "rf")
end

return M
