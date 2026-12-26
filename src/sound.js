// Roof sounds made in the browser: wind, paper, thread. Off until the visitor asks for it.
export class Sound {
  on = false;
  start() { if (this.c) return this.c.resume(); const c = (this.c = new AudioContext()), n = c.sampleRate * 3, b = c.createBuffer(1, n, c.sampleRate), d = b.getChannelData(0); let l = 0; for (let i = 0; i < n; i++) d[i] = l = l * .97 + (Math.random() * 2 - 1) * .09; this.noise = b; this.out = c.createGain(); this.out.gain.value = 0; this.out.connect(c.destination); const s = c.createBufferSource(); s.buffer = b; s.loop = true; const f = c.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 420; f.Q.value = .6; const o = c.createOscillator(), g = c.createGain(); o.frequency.value = .11; g.gain.value = 170; o.connect(g).connect(f.frequency); o.start(); s.connect(f).connect(this.out); s.start(); }
  toggle() { this.on = !this.on; if (this.on) this.start(); this.out.gain.setTargetAtTime(this.on ? .55 : 0, this.c.currentTime, .3); return this.on; }
  burst(freq, q, len, vol, hp = 'bandpass') { if (!this.on) return; const c = this.c, s = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain(), t = c.currentTime; s.buffer = this.noise; f.type = hp; f.frequency.setValueAtTime(freq, t); f.frequency.exponentialRampToValueAtTime(freq * .5, t + len); f.Q.value = q; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + .008); g.gain.exponentialRampToValueAtTime(.001, t + len); s.connect(f).connect(g).connect(c.destination); s.start(t, Math.random() * 2, len + .05); }
  flap() { [0, 70, 150].forEach((d, i) => setTimeout(() => this.burst(2400 - i * 500, .8, .12, 1.5), d)); }
  snap() { this.burst(5200, 2, .05, 3.5, 'highpass'); setTimeout(() => this.flap(), 60); }
  open() { this.burst(3800, 1, .06, 4); setTimeout(() => this.burst(6500, .5, .9, 1.6, 'highpass'), 60); }
}
