package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"time"
)

func solution(dict map[string]int) int {

	mostCommon := make([]string, 0, 3)

	for i := 0; i < 3 && len(dict) > 0; i++ {
		maxValue := ""
		maxCount := -1

		for value, count := range dict {
			if count > maxCount {
				maxValue = value
				maxCount = count
			}
		}

		mostCommon = append(mostCommon, maxValue)
		delete(dict, maxValue)
	}

	solution := 1

	for _, value := range mostCommon {
		number, err := strconv.Atoi(value)
		if err != nil {
			fmt.Println("Error converting value:", err)
			return 0
		}

		solution *= number
	}

	return solution
}

func main() {

	f, _ := os.Open("input.txt")

	scanner := bufio.NewScanner(f)

	dict := make(map[string]int)

	t1 := time.Now()

	for scanner.Scan() {
		line := scanner.Text()

		if len(line) > 0 {
			dict[line]++
		}
	}

	if err := scanner.Err(); err != nil {
		fmt.Println("Error reading input:", err)
		return
	}

	fmt.Println(solution(dict))
	t2 := time.Now()

	fmt.Println("Execution time:", t2.Sub(t1))
}
