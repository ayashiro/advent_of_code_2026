package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func detectBucket(ind, seedLength int64) int64 {
	if seedLength > ind {
		return 0
	}
	right, left := int64(0), ind+1
	ind -= seedLength
	for left-right > 1 {
		mid := right + (left-right)/2
		if mid-1 <= (ind*2)/mid {
			right = mid
		} else {
			left = mid
		}
	}
	return right
}

func indexAt(seed string, index int64) byte {
	seedLen := int64(len(seed))
	currentBucket := detectBucket(index, seedLen)
	if currentBucket == 0 {
		return seed[index]
	}
	bucketStart := seedLen + (currentBucket*(currentBucket-1))/2
	bucketIndex := index - bucketStart
	reversedIndex := currentBucket - bucketIndex - 1
	return indexAt(seed, currentBucket+reversedIndex-1)
}

/*
func construct(seed string, l int) string {
	now := []byte(seed)
	length := 1
	for len(now) < l {
		for i := length - 1; i >= 0; i-- {
			now = append(now, now[length-1+i])
		}
		length++
	}
	return string(now)
}
	*/

func main() {
	filename := os.Args[1]
	file, err := os.Open(filename)
	if err != nil {
		os.Exit(1)
	}
	defer file.Close()
	scanner := bufio.NewScanner(file)

	var lines []string
	for scanner.Scan() {
		lines = append(lines, strings.TrimSpace(scanner.Text()))
	}
	if err := scanner.Err(); err != nil {
		os.Exit(1)
	}

	seed := strings.Fields(lines[0])[1]
	stVal, err := strconv.ParseInt(strings.Fields(lines[1])[2], 10, 64)
	st := stVal - 1
	length, err := strconv.ParseInt(strings.Fields(lines[2])[2], 10, 64)

	tmp := make([]byte, 0, length)
	for i := st - 1; i < st+length-1; i++ {
		tmp = append(tmp, indexAt(seed, i))
	}
	fmt.Println(string(tmp))

	const x int64 = 100000000000000
	ans2 := make([]byte, 0, length)
	for i := x + st; i < x+st+length; i++ {
		ans2 = append(ans2, indexAt(seed, i))
	}
	fmt.Println(string(ans2))
}
