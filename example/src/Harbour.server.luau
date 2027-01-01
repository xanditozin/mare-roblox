-- The server owns the single shared board. No persistent state or remote currency.
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local Puzzle = require(script.Parent.Puzzle)
local signals = workspace.Signals
local tower = workspace.Restinga.Farol.Glass
local amber = Color3.fromRGB(255, 221, 116)
local slate = Color3.fromRGB(36, 62, 77)
local round, moves, mask = 1, 0, Puzzle.start(1)
local lastPlayer, lastPost, posts = {}, {}, {}

local function display()
	for i, post in posts do
		local lit = Puzzle.lit(mask, i)
		local lens = post.Lens
		lens.Material = if lit then Enum.Material.Neon else Enum.Material.Metal
		lens.Color = if lit then amber else slate
		lens.Glow.Enabled = lit
		post.Column.Turn.Enabled = mask ~= Puzzle.full
		local handle = post.Lever
		local target = CFrame.new(handle.Position) * CFrame.Angles(0, 0, math.rad(if lit then -58 else 58))
		TweenService:Create(handle, TweenInfo.new(0.22, Enum.EasingStyle.Back), { CFrame = target }):Play()
	end
	local done = mask == Puzzle.full
	tower.Material = if done then Enum.Material.Neon else Enum.Material.Glass
	tower.Color = if done then amber else Color3.fromRGB(68, 122, 146)
	-- One replicated attribute avoids mixed snapshots when a late player joins.
	signals:SetAttribute("Watch", string.format("%d/%d/%d/%d", round, moves, mask, Puzzle.hint(mask) or 0))
end

local function turn(player, slot)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not (root and humanoid) then
		return
	end
	local now = os.clock()
	local dist = (posts[slot].Column.Position - root.Position).Magnitude
	local previous = math.max(lastPlayer[player] or -math.huge, lastPost[slot] or -math.huge)
	if not Puzzle.allowed(mask, dist, now - previous, humanoid.Health) then
		return
	end
	lastPlayer[player], lastPost[slot] = now, now
	mask = Puzzle.flip(mask, slot)
	moves += 1
	display()
	if mask == Puzzle.full then
		task.delay(Puzzle.replaySeconds, function()
			round += 1
			mask, moves = Puzzle.start(round), 0
			display()
		end)
	end
end

Players.PlayerRemoving:Connect(function(player)
	lastPlayer[player] = nil
end)
for i = 1, 4 do
	local post = signals[tostring(i)]
	posts[i] = post
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "Turn"
	prompt.ActionText = "Turn"
	prompt.ObjectText = string.format("%02d", i)
	prompt.MaxActivationDistance = Puzzle.reach
	prompt.RequiresLineOfSight = false
	prompt.Style = Enum.ProximityPromptStyle.Custom
	prompt.Exclusivity = Enum.ProximityPromptExclusivity.OneGlobally
	prompt.KeyboardKeyCode = Enum.KeyCode.E
	prompt.GamepadKeyCode = Enum.KeyCode.ButtonX
	prompt.Triggered:Connect(function(player)
		turn(player, i)
	end)
	prompt.Parent = post.Column
	local glow = Instance.new("PointLight")
	glow.Name = "Glow"
	glow.Color = amber
	glow.Range = 9
	glow.Brightness = 1.45
	glow.Parent = post.Lens
end
display()

-- The keeper wears an oilskin and a broad sou'wester. Built-in parts only.
local function dress(character)
	local head = character:WaitForChild("Head", 10)
	if not head or character:FindFirstChild("Brim") then
		return
	end
	local jacket = Color3.fromRGB(245, 157, 32)
	local boots = Color3.fromRGB(23, 58, 78)
	local skin = Color3.fromRGB(176, 112, 75)
	local colors = character:FindFirstChildOfClass("BodyColors") or Instance.new("BodyColors")
	colors.HeadColor3 = skin
	colors.TorsoColor3 = jacket
	colors.LeftArmColor3 = jacket
	colors.RightArmColor3 = jacket
	colors.LeftLegColor3 = boots
	colors.RightLegColor3 = boots
	colors.Parent = character
	local function add(name, y, h, d, color)
		local part = Instance.new("Part")
		part.Name = name
		part.Shape = Enum.PartType.Cylinder
		part.Size = Vector3.new(h, d, d)
		part.Material = Enum.Material.Fabric
		part.Color = color
		part.CanCollide = false
		part.CanQuery = false
		part.CanTouch = false
		part.Massless = true
		part.CFrame = head.CFrame * CFrame.new(0, y, 0) * CFrame.Angles(0, 0, math.pi / 2)
		local weld = Instance.new("WeldConstraint")
		weld.Part0 = head
		weld.Part1 = part
		weld.Parent = part
		part.Parent = character
	end
	add("Brim", 0.34, 0.12, 2.12, jacket)
	add("Crown", 0.56, 0.4, 1.44, jacket)
	add("Ribbon", 0.47, 0.13, 1.47, boots)
end
local function bind(player)
	player.CharacterAdded:Connect(dress)
	if player.Character then
		task.spawn(dress, player.Character)
	end
end
Players.PlayerAdded:Connect(bind)
for _, player in Players:GetPlayers() do
	bind(player)
end

-- The pier has rails but the player can jump off. Bring swimmers back without a reset.
local function rescue(player)
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if root and root.Position.Y < -3 then
		char:PivotTo(CFrame.new(0, 4, 8))
		root.AssemblyLinearVelocity = Vector3.zero
	end
end
while task.wait(0.4) do
	for _, player in Players:GetPlayers() do
		rescue(player)
	end
end
