package main

import "strings"

// Only human progress is wrapped. Preserve the complete text, including
// exact byte counts and units; never truncate or alter machine stdout.
// Nonterminals retain the original single-record format.
func terminalProgress(line string, columns int) string {
	if columns < 1 || len(line) <= columns {
		return line
	}
	var result strings.Builder
	used := 0
	for _, word := range strings.Fields(line) {
		if used != 0 && used+1+len(word) > columns {
			result.WriteByte('\n')
			used = 0
		}
		if used != 0 {
			result.WriteByte(' ')
			used++
		}
		result.WriteString(word)
		used += len(word)
	}
	return result.String()
}
