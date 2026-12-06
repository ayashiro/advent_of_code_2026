package main

import (
	"bufio"
	"fmt"
	"os"
	"slices"
	"sort"
	"strconv"
	"strings"
)

type coord struct {
	val int
	x   int
	y   int
}

func addEdge(graph map[int]map[int]bool, u, v int) {
	if graph[u] == nil {
		graph[u] = make(map[int]bool)
	}
	graph[u][v] = true
}

func convert(graph map[int]map[int]bool, edge []int, i, j, size int) string {
	table := make([][]int, size+1)
	for r := range table {
		table[r] = make([]int, size+1)
		for c := range table[r] {
			table[r][c] = -1
		}
	}

	e1, e2 := edge[i], edge[j]
	table[0][0] = e1

	prevs := make(map[int]int)
	vv := map[int]bool{e1: true}
	qu := []int{e1}
	for len(qu) > 0 {
		now := qu[0]
		qu = qu[1:]
		for nxt := range graph[now] {
			if !vv[nxt] {
				vv[nxt] = true
				prevs[nxt] = now
				qu = append(qu, nxt)
			}
		}
	}

	visited := map[int]bool{e1: true}
	now := e2
	cnt := size
	for now != e1 {
		visited[now] = true
		table[0][cnt] = now
		now = prevs[now]
		cnt--
	}

	for x := 1; x <= size; x++ {
		for y := 0; y <= size; y++ {
			candidate := -1
			found := 0
			for nxt := range graph[table[x-1][y]] {
				if !visited[nxt] {
					candidate = nxt
					found++
				}
			}
			if found != 1 {
				panic(fmt.Sprintf("expected 1 candidate, got %d", found))
			}
			table[x][y] = candidate
			visited[candidate] = true
		}
	}

	var cons []coord
	for x, row := range table {
		for y, val := range row {
			if val == 1 || val == 2 || val == 3 || val == 2026 {
				cons = append(cons, coord{val: val, x: x, y: y})
			}
		}
	}
	if len(cons) < 4 {
		return ""
	}
	sort.Slice(cons, func(a, b int) bool {
		return cons[a].val < cons[b].val
	})

	dx := 47 - cons[0].x
	dy := 30 - cons[0].y
	if cons[1].x+dx == 29 && cons[1].y+dy == 59 && cons[2].x+dx == 56 && cons[2].y+dy == 35 {
		return fmt.Sprintf("%d,%d", cons[3].x+dx, cons[3].y+dy)
	}
	return ""
}

func main() {
	filename := os.Args[1]
	file, err := os.Open(filename)
	if err != nil {
		os.Exit(1)
	}
	defer file.Close()
	scanner := bufio.NewScanner(file)

	graph := make(map[int]map[int]bool)
	for scanner.Scan() {
		line := strings.TrimSpace(scanner.Text())
		if line == "" {
			continue
		}
		sStr, eStr, ok := strings.Cut(line, "-")
		if !ok {
			panic("invalid line: " + line)
		}
		s, err := strconv.Atoi(sStr)
		if err != nil {
			panic(err)
		}
		for _, tok := range strings.Split(eStr, ",") {
			v, err := strconv.Atoi(tok)
			if err != nil {
				panic(err)
			}
			addEdge(graph, s, v)
			addEdge(graph, v, s)
		}
	}
	if err := scanner.Err(); err != nil {
		os.Exit(1)
	}

	var edge []int
	for k, v := range graph {
		if len(v) == 2 {
			edge = append(edge, k)
		}
	}
	if len(edge) != 4 {
		panic(fmt.Sprintf("expected 4 corners, got %d", len(edge)))
	}
	slices.Sort(edge)

	type state struct {
		node  int
		depth int
	}
	cnts := make(map[int][]int)
	for _, s := range edge {
		visited := map[int]bool{s: true}
		qu := []state{{node: s, depth: 0}}
		for len(qu) > 0 {
			cur := qu[0]
			qu = qu[1:]
			cnts[cur.node] = append(cnts[cur.node], cur.depth)
			for nxt := range graph[cur.node] {
				if !visited[nxt] {
					visited[nxt] = true
					qu = append(qu, state{node: nxt, depth: cur.depth + 1})
				}
			}
		}
	}

	bestMin := -1
	bestNode := -1
	for k, v := range cnts {
		m := slices.Min(v)
		if m > bestMin || (m == bestMin && k > bestNode) {
			bestMin = m
			bestNode = k
		}
	}
	fmt.Println(bestNode)

	for i := 0; i < 4; i++ {
		for j := 0; j < 4; j++ {
			if i == j {
				continue
			}
			e1 := edge[i]
			if cnts[e1][j] == slices.Max(cnts[e1]) {
				continue
			}
			if res := convert(graph, edge, i, j, cnts[e1][j]); res != "" {
				fmt.Println(res)
			}
		}
	}
}
