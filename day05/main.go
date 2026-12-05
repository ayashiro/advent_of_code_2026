package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func convert(op string) func(int) int {
	raw := op[1 : len(op)-1]
	if len(raw) == 1 {
		t, err := strconv.Atoi(raw)
		if err != nil {
			panic(err)
		}
		return func(x int) int { return x*10 + t }
	}
	if raw[0] == '*' {
		t, err := strconv.Atoi(raw[1:])
		if err != nil {
			panic(err)
		}
		return func(x int) int { return x * t }
	}
	if raw[0] == '/' {
		t, err := strconv.Atoi(raw[1:])
		if err != nil {
			panic(err)
		}
		return func(x int) int { return x / t }
	}
	if t1, t2, ok := strings.Cut(raw, "->"); ok {
		return func(x int) int {
			replaced := strings.ReplaceAll(strconv.Itoa(x), t1, t2)
			v, err := strconv.Atoi(replaced)
			if err != nil {
				panic(err)
			}
			return v
		}
	}
	if raw == "oct" {
		return func(x int) int {
			v, err := strconv.Atoi(strconv.FormatInt(int64(x), 8))
			if err != nil {
				panic(err)
			}
			return v
		}
	}
	if raw == "bksp" {
		return func(x int) int { return x / 10 }
	}
	panic("unknown operation: " + op)
}

func main() {
	filename := os.Args[1]
	file, err := os.Open(filename)
	if err != nil {
		os.Exit(1)
	}
	defer file.Close()
	scanner := bufio.NewScanner(file)

	var operations []func(int) int
	if scanner.Scan() {
		for _, v := range strings.Fields(scanner.Text()) {
			operations = append(operations, convert(v))
		}
	}
	if err := scanner.Err(); err != nil {
		os.Exit(1)
	}

	now := map[int]struct{}{0: {}}
	for i := 0; i < 3; i++ {
		nxt := make(map[int]struct{})
		for _, op := range operations {
			for n := range now {
				nxt[op(n)] = struct{}{}
			}
		}
		now = nxt
	}
	ans1 := 0
	for n := range now {
		ans1 += n
	}
	fmt.Println(ans1)

	visited := make(map[int]bool)
	queue := []int{0}
	for len(queue) > 0 {
		cur := queue[0]
		queue = queue[1:]
		if visited[cur] {
			continue
		}
		visited[cur] = true
		for _, op := range operations {
			nxt := op(cur)
			if !visited[nxt] && nxt < 10000 {
				queue = append(queue, nxt)
			}
		}
	}
	ans2 := 0
	for n := range visited {
		ans2 += n
	}
	fmt.Println(ans2)
}
