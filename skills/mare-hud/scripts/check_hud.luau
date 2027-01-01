-- Run from Studio's client Command Bar during Play, after layout settles.
-- This snapshot prints instance paths only. Nothing is uploaded or changed.
local SCREEN_NAME = "FerryTicket" -- change to the ScreenGui you want to check
local MIN_TARGET = 44 -- project guideline, in logical pixels

local player = game:GetService("Players").LocalPlayer
assert(player, "Select the Client context in Play mode")
local gui = player:FindFirstChildOfClass("PlayerGui")
local screen = gui and gui:FindFirstChild(SCREEN_NAME)
assert(screen and screen:IsA("ScreenGui"), "Set SCREEN_NAME to a ScreenGui in PlayerGui")
assert(screen.Enabled, "Open the screen first")

local function visible(obj)
	local parent = obj
	while parent and parent ~= screen do
		if parent:IsA("GuiObject") and not parent.Visible then
			return false
		end
		if parent:IsA("CanvasGroup") and parent.GroupTransparency >= 1 then
			return false
		end
		parent = parent.Parent
	end
	return true
end

local count, problems = 0, {}
local function flag(obj, reason)
	local path = obj:GetFullName():sub(#screen:GetFullName() + 2)
	table.insert(problems, path .. " | " .. reason)
end
local function outside(obj, frame)
	local corner = obj.AbsolutePosition - frame.AbsolutePosition
	local far = corner + obj.AbsoluteSize - frame.AbsoluteSize
	return corner.X < -1 or corner.Y < -1 or far.X > 1 or far.Y > 1
end
for _, obj in screen:GetDescendants() do
	if not obj:IsA("GuiObject") or not visible(obj) then
		continue
	end
	local button = obj:IsA("GuiButton") or obj:IsA("TextBox")
	local text = obj:IsA("TextLabel") or obj:IsA("TextButton") or obj:IsA("TextBox")
	if not button and not text then
		continue
	end
	count += 1
	if text and obj.Text ~= "" and not obj.TextFits then
		flag(obj, "text does not fit")
	end
	local size = obj.AbsoluteSize
	if button and obj.Active and math.min(size.X, size.Y) < MIN_TARGET then
		flag(obj, string.format("small target %.0f x %.0f", size.X, size.Y))
	end
	-- Scrollable overflow can be intentional. Avoid treating it as a screen error.
	local scroll = obj:FindFirstAncestorWhichIsA("ScrollingFrame")
	if not scroll and outside(obj, screen) then
		flag(obj, "outside ScreenGui bounds")
	end
	local parent = obj.Parent
	while parent and parent ~= screen do
		if parent:IsA("ScrollingFrame") then
			break
		end
		if parent:IsA("GuiObject") and parent.ClipsDescendants and outside(obj, parent) then
			flag(obj, "clipped by " .. parent.Name)
			break
		end
		parent = parent.Parent
	end
end
table.sort(problems)
print(string.format("Checked %d labels and controls. %d findings.", count, #problems))
for _, problem in problems do
	print(problem)
end
return problems
