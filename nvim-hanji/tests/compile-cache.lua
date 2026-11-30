-- Regression check for the compiled highlight cache.
-- Run from the repository root:
--   XDG_STATE_HOME="$(mktemp -d)" nvim --headless --clean -l nvim-hanji/tests/compile-cache.lua
local root = vim.fn.fnamemodify(debug.getinfo(1, "S").source:sub(2), ":p:h:h")
vim.opt.rtp:append(root)

local failures = 0
local function check(ok, what)
  if not ok then
    failures = failures + 1
    io.stderr:write("FAIL: " .. what .. "\n")
  end
end

local function normal_bg()
  local bg = vim.api.nvim_get_hl(0, { name = "Normal" }).bg
  return bg and string.format("#%06X", bg) or nil
end

local hanji = require("hanji")
local dark_bg = require("hanji.palette").dark.bg:upper()

-- A transparent compile must not be reused once transparency is turned off.
hanji.setup({ theme = "dark", compile = true, transparent = true })
hanji.load()
check(normal_bg() == nil, "transparent theme leaves Normal without a background")

hanji.setup({ transparent = false })
hanji.load()
check(normal_bg() == dark_bg, "turning transparency off restores the espresso background (got "
  .. tostring(normal_bg()) .. ")")

-- And the cached opaque theme is used on the next load.
hanji.load()
check(normal_bg() == dark_bg, "second opaque load still has the espresso background")

io.stdout:write(failures == 0 and "PASS compile-cache\n" or "")
os.exit(failures == 0 and 0 or 1)
