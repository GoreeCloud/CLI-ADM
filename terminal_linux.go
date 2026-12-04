//go:build linux

package main

import (
	"io"
	"os"
	"syscall"
	"unsafe"
)

// Linux and Android share the winsize ABI. Query the actual output
// descriptor on each report so terminal resizes work without signals,
// environment overrides, dependencies or terminal control sequences.
func terminalColumns(w io.Writer) int {
	f, ok := w.(*os.File)
	if !ok {
		return 0
	}
	var size struct {
		rows, cols, xpixel, ypixel uint16
	}
	_, _, errno := syscall.Syscall(syscall.SYS_IOCTL, f.Fd(), uintptr(syscall.TIOCGWINSZ), uintptr(unsafe.Pointer(&size)))
	if errno != 0 {
		return 0
	}
	return int(size.cols)
}
