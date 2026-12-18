"""Render the Ingress vs Egress explainer: scene frames -> segments -> concat + VO mix."""
import json, os, subprocess, sys, importlib, shutil, time

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "scenes"))
FPS = 30
PAD_IN = 0.30
PAD_OUT = 0.50

durs = json.load(open(os.path.join(ROOT, "audio", "vo_durations.json")))
order = ["s1","s2","s3","s4","s5","s6","s7","s8","s9","s10","c1","c2","c3","c4","c5","s12","s13","s14"]


def render_scene(name, dur, outdir):
    mod = importlib.import_module(f"scene_{name}")
    fn = getattr(mod, f"scene_{name}")
    n = int(round(dur * FPS))
    os.makedirs(outdir, exist_ok=True)
    for i in range(n):
        t = i / FPS
        im = fn(t, dur)
        im.save(os.path.join(outdir, f"f{i:05d}.png"))


def encode_segment(name, dur, outdir):
    src = os.path.join(outdir, f"{name}.mp4")
    frame_dir = os.path.join(outdir, "frames_" + name)
    cmd = [
        "ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", os.path.join(frame_dir, "f%05d.png"),
        "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-crf", "18", "-r", str(FPS), src,
    ]
    subprocess.run(cmd, check=True)
    return src


def build_audio(segments, outdir):
    """Concat VO clips with pads; pad each scene's audio to its scene duration."""
    pieces = []
    for i, (name, dur) in enumerate(segments):
        mp3 = os.path.join(ROOT, "audio", f"{name}.mp3")
        wav = os.path.join(outdir, f"a_{name}.wav")
        # scene duration: pad_in + vo + pad_out
        # place vo at PAD_IN, total = dur
        total = dur
        delay_ms = int(PAD_IN * 1000)
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", mp3,
               "-af", f"aresample=48000,adelay={delay_ms}|{delay_ms},apad",
               "-t", f"{total:.3f}", wav]
        subprocess.run(cmd, check=True)
        pieces.append(wav)
    # concat all wavs
    listfile = os.path.join(outdir, "audio_concat.txt")
    with open(listfile, "w") as f:
        for p in pieces:
            f.write(f"file '{p}'\n")
    full = os.path.join(outdir, "full_audio.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", listfile,
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", full], check=True)
    return full


def main():
    outdir = os.path.join(ROOT, "out", "build")
    os.makedirs(outdir, exist_ok=True)
    segments = []
    for name in order:
        vo = durs[name]
        dur = PAD_IN + vo + PAD_OUT
        segments.append((name, dur))
    print("segments:", [(n, round(d, 2)) for n, d in segments], "total", round(sum(d for _, d in segments), 1))

    # 1) render frames + encode each scene
    seg_files = []
    for i, (name, dur) in enumerate(segments):
        t0 = time.time()
        frame_dir = os.path.join(outdir, "frames_" + name)
        # skip if already rendered with the right count
        n_expected = int(round(dur * FPS))
        existing = len(os.listdir(frame_dir)) if os.path.isdir(frame_dir) else 0
        if existing != n_expected:
            if os.path.isdir(frame_dir):
                shutil.rmtree(frame_dir)
            render_scene(name, dur, frame_dir)
        mp4 = encode_segment(name, dur, outdir)
        seg_files.append(mp4)
        print(f"{name}: {dur:.2f}s, {n_expected} frames, {time.time()-t0:.1f}s", flush=True)

    # 2) concat video
    vlist = os.path.join(outdir, "video_concat.txt")
    with open(vlist, "w") as f:
        for p in seg_files:
            f.write(f"file '{p}'\n")
    video_only = os.path.join(outdir, "video_only.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", vlist,
                    "-c", "copy", video_only], check=True)

    # 3) audio
    full_audio = build_audio(segments, outdir)

    # 4) mux
    final = os.path.join(ROOT, "out", "ingress-vs-egress-1080p.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video_only, "-i", full_audio,
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final], check=True)
    print("FINAL", final)


if __name__ == "__main__":
    main()
