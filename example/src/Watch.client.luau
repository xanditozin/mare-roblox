-- One harbour ticket. Every mark is readable without color.
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local LocalizationService = game:GetService("LocalizationService")
local player = Players.LocalPlayer
local pt = string.sub(LocalizationService.RobloxLocaleId, 1, 2) == "pt"
local signals = workspace:WaitForChild("Signals")
local boat = workspace:WaitForChild("Boat")
-- The boat is purely decorative. A new tide returns it to this pivot.
local mooring = boat:GetPivot()
-- Give the first view a little room, then hand zoom straight back to the player.
task.spawn(function()
	local character = player.Character or player.CharacterAdded:Wait()
	local root = character:WaitForChild("HumanoidRootPart", 10)
	if not root then
		return
	end
	local camera = workspace.CurrentCamera
	local originalZoom = player.CameraMinZoomDistance
	player.CameraMinZoomDistance = 17
	task.wait(0.15)
	camera.CFrame = CFrame.lookAt(root.Position + Vector3.new(0, 4, 17), root.Position + Vector3.new(0, 1.5, 0))
	task.wait(0.15)
	player.CameraMinZoomDistance = originalZoom
end)
local ink = Color3.fromRGB(21, 51, 69)
local paper = Color3.fromRGB(255, 244, 213)
local vermilion = Color3.fromRGB(195, 60, 32)
local sun = Color3.fromRGB(255, 186, 62)
local gui = Instance.new("ScreenGui")
gui.Name = "FerryTicket"
gui.ResetOnSpawn = false
gui.ScreenInsets = Enum.ScreenInsets.CoreUISafeInsets
gui.AutoLocalize = false
gui.Parent = player:WaitForChild("PlayerGui")

local function box(kind, name, parent, x, y, w, h, color)
	local frame = Instance.new(kind)
	frame.Name = name
	frame.BackgroundColor3 = color
	frame.BorderSizePixel = 0
	frame.Size = UDim2.fromOffset(w, h)
	frame.Position = UDim2.fromOffset(x, y)
	frame.Parent = parent
	return frame
end

local function label(parent, name, x, y, w, h, size, font)
	local l = box("TextLabel", name, parent, x, y, w, h, paper)
	l.BackgroundTransparency = 1
	l.TextColor3 = ink
	l.Font = font
	l.TextSize = size
	l.Text = ""
	l.TextXAlignment = Enum.TextXAlignment.Left
	return l
end

local ticket = box("Frame", "Pass", gui, 0, 0, 348, 66, paper)
ticket.AnchorPoint = Vector2.new(0.5, 0)
ticket.Position = UDim2.new(0.5, 0, 0, 8)
local scale = Instance.new("UIScale", ticket)
local function fit()
	local size = gui.AbsoluteSize
	ticket.Position = UDim2.new(if size.X > 620 and size.Y < 490 then 0.625 else 0.5, 0, 0, 8)
	scale.Scale = math.min(1.15, (gui.AbsoluteSize.X - 12) / 348, math.max(1, gui.AbsoluteSize.Y / 490))
end
gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(fit)
fit()
local tab = box("Frame", "Stub", ticket, 0, 0, 51, 66, vermilion)
local tide = label(tab, "Tide", 0, 6, 51, 18, 14, Enum.Font.Oswald)
tide.Text = if pt then "MARÉ" else "TIDE"
local number = label(tab, "Number", 0, 21, 51, 38, 29, Enum.Font.Oswald)
for _, l in { tide, number } do
	l.TextColor3 = paper
	l.TextXAlignment = Enum.TextXAlignment.Center
end
local goal = label(ticket, "Order", 63, 3, 175, 32, 20, Enum.Font.Oswald)
local note = label(ticket, "Note", 63, 33, 281, 27, 16, Enum.Font.SourceSansSemibold)
local lamps = {}
for i = 1, 4 do
	local slot = box("Frame", "Slot" .. i, ticket, 232 + (i - 1) * 27, 8, 23, 23, ink)
	local index = label(slot, "Number", 0, 0, 23, 23, 17, Enum.Font.Oswald)
	index.Text = tostring(i)
	index.TextXAlignment = Enum.TextXAlignment.Center
	lamps[i] = index
end
local function chime(done, on)
	local sound = Instance.new("Sound")
	sound.SoundId = if done then "rbxasset://sounds/impact_water.mp3" else "rbxasset://sounds/volume_slider.ogg"
	sound.Volume = if done then 0.44 else 0.32
	sound.PlaybackSpeed = if done then 0.8 else (if on then 1.24 else 0.9)
	sound.Parent = gui
	sound:Play()
	game:GetService("Debris"):AddItem(sound, 4)
end

local sail = Instance.new("NumberValue")
sail.Changed:Connect(function(v)
	boat:PivotTo(mooring + Vector3.new(-22 * v, 0.28 * math.sin(v * math.pi * 6), 20 * v))
end)
local crossing
local version = 0
local prior = nil
local previousCount = 0
local function show()
	local data = signals:GetAttribute("Watch")
	if not data or prior == data then
		return
	end
	local fields = string.split(data, "/")
	local round, moves, mask, hint = tonumber(fields[1]), tonumber(fields[2]), tonumber(fields[3]), tonumber(fields[4])
	local done = mask == 15
	version += 1
	local current = version
	number.Text = string.format("%02d", (round - 1) % 99 + 1)
	goal.Text = if done
		then (if pt then "BARCO À VISTA!" else "BOAT IN SIGHT!")
		else (if pt then "ACENDA AS QUATRO" else "LIGHT ALL FOUR")
	note.Text = if done
		then (if pt then "Canal livre. Lá vem a próxima maré." else "Channel clear. Next tide coming in.")
		else (if pt
			then "Vire a alavanca. As vizinhas mudam junto."
			else "Flip one lamp and its neighbours flip too.")
	local count = 0
	for i, index in lamps do
		local lit = bit32.btest(mask, bit32.lshift(1, i - 1))
		if lit then
			count += 1
		end
		index.Parent.BackgroundColor3 = if lit then sun else ink
		index.TextColor3 = if lit then ink else paper
		index.Parent.Rotation = if lit then -4 else 0
		index.Text = if lit then "+" else tostring(i)
	end
	if prior and moves > 0 then
		chime(done, count > previousCount)
	end
	previousCount = count
	prior = data
	if moves == 0 or done then
		if crossing then
			crossing:Cancel()
		end
		crossing = TweenService:Create(
			sail,
			TweenInfo.new(if done then 5 else 2, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut),
			{ Value = if done then 1 else 0 }
		)
		crossing:Play()
	end
	if not done then
		task.delay(if moves >= 5 then 4 else 12, function()
			if current == version then
				note.Text = if pt
					then ("Tente a " .. hint .. ". Conte as marcas no cais.")
					else ("Try lever " .. hint .. ". Count the stripes.")
			end
		end)
	end
end
-- Anchor to the safe area so a player's body never hides the touch target.
local interact = box("TextButton", "Crank", gui, 0, 0, 154, 50, ink)
interact.AnchorPoint = Vector2.new(0.5, 1)
interact.Position = UDim2.new(0.5, 0, 1, -18)
interact.Font = Enum.Font.Oswald
interact.TextSize = 22
interact.TextColor3 = paper
interact.Visible = false
interact.Selectable = false
box("Frame", "Stripe", interact, 0, 0, 7, 50, sun)
local active = nil
local function appeared(prompt, device)
	if not prompt:IsDescendantOf(signals) then
		return
	end
	active = prompt
	local key = if device == Enum.ProximityPromptInputType.Touch
		then ""
		elseif device == Enum.ProximityPromptInputType.Gamepad then "X   /   "
		else "E   /   "
	interact.Text = key .. (if pt then "VIRAR  " else "TURN  ") .. prompt.ObjectText
	interact.Visible = true
end
local service = game:GetService("ProximityPromptService")
service.PromptShown:Connect(appeared)
service.PromptHidden:Connect(function(prompt)
	if active == prompt then
		active = nil
		interact.Visible = false
	end
end)
interact.Activated:Connect(function()
	local prompt = active
	if prompt and prompt.Enabled then
		prompt:InputHoldBegin()
		prompt:InputHoldEnd()
	end
end)

signals:GetAttributeChangedSignal("Watch"):Connect(show)
show()
for i = 1, 4 do
	local prompt = signals:WaitForChild(tostring(i)):WaitForChild("Column"):WaitForChild("Turn")
	prompt.AutoLocalize = false
	prompt.ActionText = if pt then "Virar" else "Turn"
end
