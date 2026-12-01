/* romtest + a profile of the sound driver: for frames PERF_FROM..PERF_TO it counts the
 * instructions executed (all, and inside the sound driver: audio.S in ROM and its copy in
 * IWRAM) and the stores to I/O registers by block (sound, DMA, timers, the rest), then
 * prints the averages per frame. Build like cover.c (needs the trace hooks, README.md). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
extern void (*armTraceExec)(uint32_t pc, int thumb);
extern void (*gbaTraceStore)(uint32_t address, uint32_t value, uint32_t pc, int size);
static unsigned perf_from, perf_to;
static unsigned long long n_all, n_audio, st_snd, st_dma, st_tmr, st_io, st_snd_audio;
static unsigned perf_frame(void);
static uint32_t wait_pc;			/* the main loop's wait for VBlank (PERF_WAIT) */
static unsigned waits, lines_max, last_wait_frame;
static unsigned long long lines_sum;
static unsigned hist[8];			/* frames by scanlines used: <114, <160, <228, ... */
static unsigned read_vcount(void);
static unsigned long long io_hist[0x400 / 2];
static unsigned hist_rom[0x3000 / 2], hist_iw[0x1400 / 2];	/* executions per halfword (PERF_HIST) */
static int in_audio(uint32_t pc) {
	return (pc >= 0x08014900 && pc < 0x08017730) || (pc >= 0x03005194 && pc < 0x03006580);
}
static void ex(uint32_t pc, int thumb) {
	(void) thumb;
	unsigned f = perf_frame();
	if (f < perf_from || f > perf_to) return;
	++n_all;
	if (in_audio(pc)) {
		++n_audio;
		if (pc >= 0x03005194 && pc < 0x03006580) ++hist_iw[(pc - 0x03005194) / 2];
		else if (pc >= 0x08014900 && pc < 0x08017730) ++hist_rom[(pc - 0x08014900) / 2];
	}
	if (wait_pc && pc == wait_pc && f != last_wait_frame) {
		/* the frame's work started at VBlank (line 160): lines used = (vcount - 160) mod 228 */
		unsigned used = (read_vcount() + 228 - 160) % 228;
		last_wait_frame = f;
		++waits;
		lines_sum += used;
		if (used > lines_max) lines_max = used;
		++hist[used < 114 ? 0 : used < 160 ? 1 : used < 200 ? 2 : 3];
	}
}
static void st(uint32_t a, uint32_t v, uint32_t pc, int size) {
	(void) v; (void) size;
	unsigned f = perf_frame();
	if (f < perf_from || f > perf_to || (a >> 24) != 4) return;
	a &= 0x3ff;
	++io_hist[a / 2];
	if (a >= 0x60 && a < 0xb0) { ++st_snd; if (in_audio(pc)) ++st_snd_audio; }
	else if (a >= 0xb0 && a < 0xe0) ++st_dma;
	else if (a >= 0x100 && a < 0x110) ++st_tmr;
	else ++st_io;
}
#define main romtest_main
#include "romtest.c"  /* build: see README.md (needs mgba-trace-hooks.patch) */
#undef main
#include <mgba/internal/gba/gba.h>
static unsigned perf_frame(void) { return cur_frame; }
static unsigned read_vcount(void) { return ((struct GBA*) g_core->board)->video.vcount; }
int main(int argc, char** argv) {
	perf_from = getenv("PERF_FROM") ? strtoul(getenv("PERF_FROM"), NULL, 0) : 1;
	perf_to = getenv("PERF_TO") ? strtoul(getenv("PERF_TO"), NULL, 0) : 0xffffffff;
	wait_pc = getenv("PERF_WAIT") ? strtoul(getenv("PERF_WAIT"), NULL, 16) : 0;
	armTraceExec = ex;
	gbaTraceStore = st;
	int r = romtest_main(argc, argv);
	double n = perf_to - perf_from + 1;
	fprintf(stderr, "perf frames %u-%u: instr/frame %.0f, sound driver %.0f (%.1f%%); io stores/frame: sound %.1f (driver %.1f), dma %.1f, timers %.1f, other %.1f\n",
		perf_from, perf_to, n_all / n, n_audio / n, 100.0 * n_audio / (n_all ? n_all : 1),
		st_snd / n, st_snd_audio / n, st_dma / n, st_tmr / n, st_io / n);
	if (getenv("PERF_IO")) {	/* "register count" per I/O halfword written */
		FILE* h = fopen(getenv("PERF_IO"), "w");
		for (unsigned i = 0; i < 0x200; ++i) if (io_hist[i]) fprintf(h, "%03x %llu\n", i * 2, io_hist[i]);
		fclose(h);
	}
	if (getenv("PERF_HIST")) {	/* "rom|iw offset count" per executed halfword */
		FILE* h = fopen(getenv("PERF_HIST"), "w");
		for (unsigned i = 0; i < sizeof(hist_rom) / sizeof(hist_rom[0]); ++i) if (hist_rom[i]) fprintf(h, "rom %x %u\n", i * 2, hist_rom[i]);
		for (unsigned i = 0; i < sizeof(hist_iw) / sizeof(hist_iw[0]); ++i) if (hist_iw[i]) fprintf(h, "iw %x %u\n", i * 2, hist_iw[i]);
		fclose(h);
	}
	if (wait_pc) {
		fprintf(stderr, "perf waits %u in %.0f frames; scanlines used per frame (of 228): mean %.0f, max %u; frames using <114 %u, 114-159 %u, 160-199 %u, 200+ %u\n",
			waits, n, waits ? (double) lines_sum / waits : 0, lines_max, hist[0], hist[1], hist[2], hist[3]);
	}
	return r;
}
