/* romtest + a profile of the sound driver: for frames PERF_FROM..PERF_TO it counts the
 * instructions executed (all, and inside the sound driver: audio.S in ROM and its copy in
 * IWRAM) and the stores to I/O registers by block (sound, DMA, timers, the rest), then
 * prints the averages per frame. PERF_SFX=file logs every sound effect started (frame, id). Build like cover.c (needs the trace hooks, README.md). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
extern void (*armTraceExec)(uint32_t pc, int thumb);
extern void (*gbaTraceLoad)(uint32_t address, uint32_t pc, int kind);
extern void (*gbaTraceStore)(uint32_t address, uint32_t value, uint32_t pc, int size);
static unsigned perf_from, perf_to;
static unsigned long long n_all, n_audio, st_snd, st_dma, st_tmr, st_io, st_snd_audio;
static unsigned perf_frame(void);
static uint32_t wait_pc;			/* the main loop's wait for VBlank (PERF_WAIT) */
static unsigned waits, lines_max, last_wait_frame;
static unsigned long long lines_sum;
static unsigned hist[8];			/* frames by scanlines used: <114, <160, <228, ... */
static unsigned read_vcount(void);
static unsigned* all_rom;			/* PERF_ALL: executions per halfword, ROM (16 MB) and IWRAM */
static unsigned all_iw[0x8000 / 2];
static unsigned long long* cyc_rom;		/* with PERF_ALL: cycles charged to each halfword */
static unsigned long long cyc_iw[0x8000 / 2], cyc_total, *cyc_slot;
static uint64_t cyc_prev;
static uint64_t now_cycles(void);
static uint32_t vol_pc;				/* PERF_VOL: a pc where r4 holds a voice's volume, r7 its step */
static unsigned long long vol_zero, vol_n;
static unsigned vol_hist[9];
static int32_t reg(const char* name);
static FILE* sfx_log;				/* PERF_SFX: "frame id" for each audio_new_fx[_with_dur] call */
static int in_audio(uint32_t pc);
static uint8_t rom_pages_audio[0x02000000 / 4096], rom_pages_other[0x02000000 / 4096];
static unsigned long long rom_reads_audio;
static void ld(uint32_t a, uint32_t pc, int kind) {
	(void) kind;
	unsigned f = perf_frame();
	if (f < perf_from || f > perf_to || a < 0x08000000 || a >= 0x0a000000) return;
	if (in_audio(pc)) { rom_pages_audio[(a - 0x08000000) / 4096] = 1; ++rom_reads_audio; }
	else rom_pages_other[(a - 0x08000000) / 4096] = 1;
}
static unsigned long long io_hist[0x400 / 2];
static unsigned hist_rom[0x3000 / 2], hist_iw[0x1400 / 2];	/* executions per halfword (PERF_HIST) */
static int in_audio(uint32_t pc) {
	return (pc >= 0x08014900 && pc < 0x08017730) || (pc >= 0x03005194 && pc < 0x03006580);
}
static void ex(uint32_t pc, int thumb) {
	(void) thumb;
	unsigned f = perf_frame();
	if (sfx_log && (pc == 0x08016230 || pc == 0x08016234)) fprintf(sfx_log, "%u %d\n", f, reg("r0"));
	if (f < perf_from || f > perf_to) return;
	++n_all;
	if (all_rom) {
		uint64_t t = now_cycles();
		if (cyc_slot && t > cyc_prev && t - cyc_prev < 2000) { *cyc_slot += t - cyc_prev; cyc_total += t - cyc_prev; }
		cyc_prev = t;
		cyc_slot = NULL;
		if (pc >= 0x08000000 && pc < 0x09000000) { ++all_rom[(pc - 0x08000000) / 2]; cyc_slot = &cyc_rom[(pc - 0x08000000) / 2]; }
		else if (pc >= 0x03000000 && pc < 0x03008000) { ++all_iw[(pc - 0x03000000) / 2]; cyc_slot = &cyc_iw[(pc - 0x03000000) / 2]; }
	}
	if (in_audio(pc)) {
		++n_audio;
		if (pc >= 0x03005194 && pc < 0x03006580) ++hist_iw[(pc - 0x03005194) / 2];
		else if (pc >= 0x08014900 && pc < 0x08017730) ++hist_rom[(pc - 0x08014900) / 2];
	}
	if (vol_pc && pc == vol_pc) {
		int32_t v = reg("r4");
		++vol_n;
		if (v == 0) ++vol_zero;
		int b = 0;
		while (b < 8 && (1 << b) <= v) ++b;
		++vol_hist[b];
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
#include <mgba/core/timing.h>
static uint64_t now_cycles(void) { return mTimingCurrentTime(&((struct GBA*) g_core->board)->timing); }
static int32_t reg(const char* name) { int32_t v = 0; g_core->readRegister(g_core, name, &v); return v; }
static unsigned read_vcount(void) { return ((struct GBA*) g_core->board)->video.vcount; }
int main(int argc, char** argv) {
	perf_from = getenv("PERF_FROM") ? strtoul(getenv("PERF_FROM"), NULL, 0) : 1;
	perf_to = getenv("PERF_TO") ? strtoul(getenv("PERF_TO"), NULL, 0) : 0xffffffff;
	wait_pc = getenv("PERF_WAIT") ? strtoul(getenv("PERF_WAIT"), NULL, 16) : 0;
	vol_pc = getenv("PERF_VOL") ? strtoul(getenv("PERF_VOL"), NULL, 16) : 0;
	if (getenv("PERF_ALL")) { all_rom = calloc(0x01000000 / 2, sizeof(unsigned)); cyc_rom = calloc(0x01000000 / 2, sizeof(unsigned long long)); }
	if (getenv("PERF_SFX")) sfx_log = fopen(getenv("PERF_SFX"), "w");
	armTraceExec = ex;
	gbaTraceStore = st;
	gbaTraceLoad = ld;
	int r = romtest_main(argc, argv);
	double n = perf_to - perf_from + 1;
	fprintf(stderr, "perf frames %u-%u: instr/frame %.0f, sound driver %.0f (%.1f%%); io stores/frame: sound %.1f (driver %.1f), dma %.1f, timers %.1f, other %.1f\n",
		perf_from, perf_to, n_all / n, n_audio / n, 100.0 * n_audio / (n_all ? n_all : 1),
		st_snd / n, st_snd_audio / n, st_dma / n, st_tmr / n, st_io / n);
	{
		unsigned pa = 0, po = 0, both = 0;
		for (unsigned i = 0; i < sizeof(rom_pages_audio); ++i) { pa += rom_pages_audio[i]; po += rom_pages_other[i]; both += rom_pages_audio[i] && rom_pages_other[i]; }
		fprintf(stderr, "perf rom: sound driver reads %.0f/frame from %u 4 KB pages; the rest of the game touches %u pages (%u shared)\n",
			rom_reads_audio / n, pa, po, both);
	}
	if (all_rom) {	/* "address count" per executed halfword */
		FILE* h = fopen(getenv("PERF_ALL"), "w");
		for (unsigned i = 0; i < 0x01000000 / 2; ++i) if (all_rom[i]) fprintf(h, "%08x %u %llu\n", 0x08000000 + i * 2, all_rom[i], cyc_rom[i]);
		for (unsigned i = 0; i < 0x8000 / 2; ++i) if (all_iw[i]) fprintf(h, "%08x %u %llu\n", 0x03000000 + i * 2, all_iw[i], cyc_iw[i]);
		fclose(h);
	}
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
	if (vol_pc) {
		fprintf(stderr, "perf voices mixed %.2f/frame, volume 0: %.2f/frame; by volume bits:", vol_n / n, vol_zero / n);
		for (int b = 0; b < 9; ++b) fprintf(stderr, " %u", vol_hist[b]);
		fprintf(stderr, "\n");
	}
	if (sfx_log) fclose(sfx_log);
	if (wait_pc) {
		fprintf(stderr, "perf waits %u in %.0f frames; scanlines used per frame (of 228): mean %.0f, max %u; frames using <114 %u, 114-159 %u, 160-199 %u, 200+ %u\n",
			waits, n, waits ? (double) lines_sum / waits : 0, lines_max, hist[0], hist[1], hist[2], hist[3]);
	}
	return r;
}
