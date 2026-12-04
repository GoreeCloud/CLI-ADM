package main

import (
	"bytes"
	"flag"
	"fmt"
	"io"
	"strings"
)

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

// Help is deliberately readable even when redirected. Use at most 40
// columns, preserving whole option names, descriptions and default values.
// Do not wrap machine records or arbitrary diagnostic messages.
func helpLine(w io.Writer, line string) {
	trimmed := strings.TrimLeft(line, " \t")
	indent := ""
	if trimmed != line {
		indent = "  "
	}
	if trimmed == "" {
		fmt.Fprintln(w)
		return
	}
	wrapped := terminalProgress(trimmed, 40-len(indent))
	for _, row := range strings.Split(wrapped, "\n") {
		fmt.Fprintln(w, indent+row)
	}
}

func compactFlagHelp(fs *flag.FlagSet, w io.Writer) {
	fs.SetOutput(w)
	fs.Usage = func() {
		helpLine(w, "Usage: gc-adm "+fs.Name()+" [options]")
		original := fs.Output()
		var defaults bytes.Buffer
		fs.SetOutput(&defaults)
		fs.PrintDefaults()
		fs.SetOutput(original)
		for _, row := range strings.Split(strings.TrimSuffix(defaults.String(), "\n"), "\n") {
			helpLine(w, row)
		}
	}
}
