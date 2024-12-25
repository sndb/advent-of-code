package main

import (
	"fmt"
	"io"
	"os"
	"strings"
)

func main() {
	const cols = 5
	const rows = 7

	type pins [cols]int

	data, _ := io.ReadAll(os.Stdin)
	locks := []pins{}
	keys := []pins{}
	for _, split := range strings.Split(string(data), "\n\n") {
		shape := pins{}
		scheme := strings.Fields(split)
		for c := range cols {
			for r := 1; r < rows-1; r++ {
				if scheme[r][c] == '#' {
					shape[c]++
				}
			}
		}

		if scheme[0][0] == '#' {
			locks = append(locks, shape)
		} else {
			keys = append(keys, shape)
		}
	}

	fit := func(p1, p2 pins) bool {
		for c := range cols {
			if p1[c]+p2[c] > rows-2 {
				return false
			}
		}
		return true
	}

	answer := 0
	for _, l := range locks {
		for _, k := range keys {
			if fit(l, k) {
				answer++
			}
		}
	}
	fmt.Println(answer)
}
