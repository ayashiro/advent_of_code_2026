package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func checkMinRotation(s string) int {
	n := len(s)
	bucket := make([]byte, n)
	for p := 1; p < n; p++ {
		clear(bucket[:p])
		ok := true
		for j := 0; j < n; j++ {
			c := s[j]
			if c == '?' {
				continue
			}
			r := j % p
			if bucket[r] == 0 {
				bucket[r] = c
			} else if bucket[r] != c {
				ok = false
				break
			}
		}
		if ok {
			return p
		}
	}
	return n
}

func main() {
	filename := os.Args[1]
	file, err := os.Open(filename)
	if err != nil {
		os.Exit(1)
	}
	defer file.Close()
	scanner := bufio.NewScanner(file)

	ans := 0
	var sb strings.Builder
	for scanner.Scan() {
		t := strings.TrimSpace(scanner.Text())
		ans += checkMinRotation(t)
		sb.WriteString(t)
	}
	if err := scanner.Err(); err != nil {
		os.Exit(1)
	}

	fmt.Println(ans)
	fmt.Println(checkMinRotation(sb.String()))
}
