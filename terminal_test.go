package main

import (
	"bytes"
	"context"
	"strings"
	"testing"
)

func TestCompactRootHelp(t *testing.T) {
	var out, logs bytes.Buffer
	if run(context.Background(), []string{"help"}, &out, &logs) != 0 || logs.Len() != 0 {
		t.Fatal("help dispatch failed")
	}
	for _, line := range strings.Split(out.String(), "\n") {
		if len(line) > 40 {
			t.Fatalf("help exceeds 40 columns: %q", line)
		}
	}
	for _, word := range []string{"get ", "ftp ", "dav ", "mirror ", "metalink ", "queue ", "status ", "api ", "mcp ", "version ", "No telemetry."} {
		if !strings.Contains(out.String(), word) {
			t.Fatalf("missing help entry %q", word)
		}
	}
}

func TestTerminalProgressPreservesInformation(t *testing.T) {
	p := &transferProgress{}
	p.total.Store(1 << 50)
	p.staged.Store(1 << 49)
	for _, total := range []int64{1 << 50, -1, 1 << 49} {
		p.total.Store(total)
		line := progressLine(10000, p, 123456)
		if terminalProgress(line, 0) != line {
			t.Fatal("redirected progress changed")
		}
		for _, width := range []int{40, 80, 120} {
			formatted := terminalProgress(line, width)
			if strings.Join(strings.Fields(formatted), " ") != line {
				t.Fatal("progress information changed")
			}
			for _, row := range strings.Split(formatted, "\n") {
				if len(row) > width {
					t.Fatalf("progress exceeds %d: %q", width, row)
				}
			}
		}
	}
	var b bytes.Buffer
	if terminalColumns(&b) != 0 {
		t.Fatal("buffer treated as terminal")
	}
}

func TestCompactSubcommandHelp(t *testing.T) {
	for _, args := range [][]string{
		{"get", "--help"}, {"ftp", "--help"}, {"ftp", "get", "--help"},
		{"dav", "--help"}, {"dav", "list", "--help"}, {"mirror", "--help"},
		{"metalink", "--help"}, {"metalink", "inspect", "--help"},
		{"metalink", "get", "--help"}, {"queue", "--help"},
		{"queue", "--state", t.TempDir() + "/queue", "add", "--help"},
		{"queue", "--state", t.TempDir() + "/queue", "run", "--help"},
		{"api", "--help"}, {"mcp", "--help"},
	} {
		var out, logs bytes.Buffer
		if rc := run(context.Background(), args, &out, &logs); rc != 0 {
			t.Fatalf("help failed %v: %d", args, rc)
		}
		all := out.String() + logs.String()
		if !strings.Contains(all, "Usage:") {
			t.Fatalf("missing usage %v", args)
		}
		for _, line := range strings.Split(all, "\n") {
			if len(line) > 40 {
				t.Fatalf("%v exceeds 40 columns: %q", args, line)
			}
		}
	}
}
