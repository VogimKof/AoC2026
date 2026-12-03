package main

import (
	"bufio"
	"fmt"
	"os"
)

type Point struct{ X, Y int }

func solution(grid [][]string) int {

	squares := 0

	var m, n int = len(grid), len(grid[0])
	hashes := map[Point]bool{}

	for row := range m {
		for col := range n {
			if grid[row][col] == "#" {
				hashes[Point{row, col}] = true
			}
		}
	}

	for p := range hashes {
		for q := range hashes {
			a, b := q.X-p.X, q.Y-p.Y
			if a > 0 && b >= 0 && hashes[Point{q.X - b, q.Y + a}] && hashes[Point{p.X - b, p.Y + a}] {
				squares++
			}
		}
	}

	return squares
}

func main() {

	f, _ := os.Open("input.txt")

	scanner := bufio.NewScanner(f)

	grid := make([][]string, 0)

	for scanner.Scan() {
		line := scanner.Text()

		if len(line) > 0 {
			row := make([]string, len(line))
			for i, char := range line {
				row[i] = string(char)
			}
			grid = append(grid, row)
		}
	}

	if err := scanner.Err(); err != nil {
		fmt.Println("Error reading input:", err)
		return
	}

	fmt.Println(solution(grid))

}
