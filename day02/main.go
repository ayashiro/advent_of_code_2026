package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

const base = "roygbv"

func farestPositionInCurrentBucket(currentPosition int, rest []int) int {
	n := len(rest)
	for nextPosition := currentPosition + n; nextPosition > currentPosition; nextPosition-- {
		if rest[nextPosition%n] > 0 {
			return nextPosition % n
		}
	}
	return -1
}

func buildIndexForBase() map[rune]int {
	d := make(map[rune]int, len(base))
	for i, v := range base {
		d[v] = i
	}
	return d
}

func solve(s string) int {
	d := buildIndexForBase()
	currentPosition := 0
	ans := 0
	baseSize := len(base)

	for _, a := range s {
		nextPosition, ok := d[a]
		if !ok {
			panic(fmt.Sprintf("unexpected character: %q", a))
		}
		if nextPosition > currentPosition {
			ans += nextPosition - currentPosition
		} else {
			ans += nextPosition + baseSize - currentPosition
		}
		currentPosition = nextPosition
	}
	return ans
}

func solve2(s string) int {
	d := buildIndexForBase()
	baseSize := len(base)
	restOfBucket := make([]int, baseSize)
	count := 0
	for _, v := range s {
		idx, ok := d[v]
		if !ok {
			panic(fmt.Sprintf("unexpected character: %q", v))
		}
		restOfBucket[idx]++
		count++
	}

	ans := 0
	currentPosition := 0
	for i := 0; i < count; i++ {
		nextPosition := farestPositionInCurrentBucket(currentPosition, restOfBucket)
		if nextPosition < 0 {
			panic("no remaining character")
		}
		if nextPosition > currentPosition {
			ans += nextPosition - currentPosition
		} else {
			ans += nextPosition + baseSize - currentPosition
		}
		restOfBucket[nextPosition]--
		currentPosition = nextPosition
	}
	return ans
}

func main() {
	filename := os.Args[1]
	file, _ := os.Open(filename)
	defer file.Close()

	scanner := bufio.NewScanner(file)
	defer scanner.Err()
	for scanner.Scan() {
		line := strings.TrimSpace(scanner.Text())
		fmt.Println("silver:", solve(line))
		fmt.Println("gold:", solve2(line))
	}
}
