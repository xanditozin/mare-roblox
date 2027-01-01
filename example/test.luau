--!strict
local puzzle = require("./src/Puzzle")
-- An independent breadth-first walk from the lit board gives the shortest solution lengths.
local distance: { [number]: number } = { [15] = 0 }
local queue = { 15 }
local head = 1
while head <= #queue do
	local board = queue[head]
	head += 1
	for i = 1, 4 do
		local nextBoard = puzzle.flip(board, i)
		assert(puzzle.flip(nextBoard, i) == board)
		for j = 1, 4 do
			assert((puzzle.lit(board, j) ~= puzzle.lit(nextBoard, j)) == (math.abs(i - j) <= 1))
		end
		if not distance[nextBoard] then
			distance[nextBoard] = distance[board] + 1
			table.insert(queue, nextBoard)
		end
	end
end
assert(#queue == 16)
local seen: { [number]: boolean } = {}
for i = 1, 15 do
	local board = puzzle.start(i)
	assert(distance[board] and board ~= 15 and not seen[board])
	seen[board] = true
	local choice = assert(puzzle.hint(board))
	assert(distance[puzzle.flip(board, choice)] == distance[board] - 1)
end
assert(puzzle.hint(15) == nil)
assert(puzzle.start(16) == puzzle.start(1))
assert(not puzzle.allowed(15, 1, 2, 100))
assert(not puzzle.allowed(0, 7, 2, 100))
assert(not puzzle.allowed(4, 0, 0, 100))
assert(not puzzle.allowed(0, 0, 1, 0))
assert(not puzzle.allowed(0, 0 / 0, 1, 100))
assert(puzzle.allowed(2, puzzle.reach, puzzle.rearm, 1))
print("Farol do Sal | 16 states, 64 transitions, shortest hints and interaction guards passed")
