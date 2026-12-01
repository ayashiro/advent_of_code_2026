package main

import (
	"bufio"
	"fmt"
	"os"
	"sort"
	"strconv"
)

type entry struct {
	key   int
	count int
}

func main() {
	filename := os.Args[1]
	file, err := os.Open(filename)
	if err != nil {
		os.Exit(1)
	}
	defer file.Close()
	scanner := bufio.NewScanner(file)

	counts := make(map[int]int)
	for scanner.Scan() {
		line := scanner.Text()
		n, _ := strconv.Atoi(line)
		counts[n]++
	}

	entries := make([]entry, 0)
	for k, v := range counts {
		entries = append(entries, entry{key: k, count: v})
	}
	sort.Slice(entries, func(i, j int) bool {
		if entries[i].count != entries[j].count {
			return entries[i].count > entries[j].count
		}
		return entries[i].key > entries[j].key
	})

	n := len(entries)
	fmt.Println(entries[0].key * entries[1].key * entries[2].key)
	fmt.Println(entries[n-1].key * entries[n-2].key * entries[n-3].key)
}
