//go:build !linux

package main

import "io"

func terminalColumns(io.Writer) int { return 0 }
