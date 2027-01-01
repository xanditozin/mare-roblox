--!strict
-- Bit zero is the left end of the pier. All moves are their own inverse.
local Puzzle = {}
local toggles = { 3, 7, 14, 12 }
local tides = { 3, 0, 6, 5, 9, 1, 7, 10, 4, 2, 13, 11, 8, 12, 14 }

Puzzle.full = 15
Puzzle.replaySeconds = 9
Puzzle.rearm = 0.38
Puzzle.reach = 6.5

function Puzzle.start(round: number): number
	return tides[(round - 1) % #tides + 1]
end

function Puzzle.lit(mask: number, slot: number): boolean
	return bit32.btest(mask, bit32.lshift(1, slot - 1))
end

function Puzzle.flip(mask: number, slot: number): number
	assert(toggles[slot], "Invalid post")
	return bit32.bxor(mask, toggles[slot])
end

function Puzzle.allowed(mask: number, distance: number, elapsed: number, health: number): boolean
	return mask ~= Puzzle.full and distance >= 0 and distance <= Puzzle.reach and elapsed >= Puzzle.rearm and health > 0
end

-- Four independent switches. Try each subset once, then point to its first switch.
function Puzzle.hint(mask: number): number?
	if mask == Puzzle.full then
		return nil
	end
	for subset = 1, Puzzle.full do
		local attempt, first = mask, nil :: number?
		for slot = 1, 4 do
			if Puzzle.lit(subset, slot) then
				first = first or slot
				attempt = Puzzle.flip(attempt, slot)
			end
		end
		if attempt == Puzzle.full then
			return first
		end
	end
	return nil
end

return table.freeze(Puzzle)
