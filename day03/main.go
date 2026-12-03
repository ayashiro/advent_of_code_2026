package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

type point struct {
	x int
	y int
}

func main() {
	filename := os.Args[1]
	file, err := os.Open(filename)
	if err != nil {
		os.Exit(1)
	}
	defer file.Close()
	scanner := bufio.NewScanner(file)

	positions := make([]point, 0)
	ind := make(map[point]bool)
	for i := 0; scanner.Scan(); i++ {
		line := strings.TrimSpace(scanner.Text())
		for j, v := range line {
			if v == '#' {
				p := point{x: i, y: j}
				positions = append(positions, p)
				ind[p] = true
			}
		}
	}
	if err := scanner.Err(); err != nil {
		os.Exit(1)
	}

	ans1 := 0
	ans2 := 0
	for i := 0; i < len(positions); i++ {
		for j := i + 1; j < len(positions); j++ {
			x1, y1 := positions[i].x, positions[i].y
			x2, y2 := positions[j].x, positions[j].y
			dx := x2 - x1
			dy := y2 - y1
			ddx := dy
			ddy := -dx
			p3 := point{x: x1 + ddx, y: y1 + ddy}
			p4 := point{x: x2 + ddx, y: y2 + ddy}
			if ind[p3] && ind[p4] {
				ans2++
				if dx == 0 {
					ans1++
				}
			}
		}
	}

	fmt.Println(ans1, ans2/2)
}
