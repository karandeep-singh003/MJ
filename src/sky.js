// The skies behind the town and behind "What we cut". They are painted by the canvas: as page backgrounds these gradients made the browser stop for one or two frames when they came in.
import * as THREE from 'three'; const HEX = (h) => new THREE.Vector3(...[1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255));
const LOOK = [
  { a: '#1577D6', b: '#1E88E5', c: '#6CBCF7', stop: [.34, .76] }, // four o'clock
  { a: '#0F0A2C', b: '#1B1250', c: '#3A2A7C', stop: [.45, .74] }, // nine o'clock
  { a: '#4E1257', b: '#7A1B63', c: '#7A1B63', stop: [.62, .9], glow: 1 }, // the last of the evening
];
export const sky = (n) => { const l = LOOK[n], m = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { a: { value: HEX(l.a) }, b: { value: HEX(l.b) }, c: { value: HEX(l.c) }, s: { value: new THREE.Vector2(...l.stop) }, glow: { value: l.glow || 0 } },
  vertexShader: 'varying vec2 v; void main() { v = vec2(position.x * .5 + .5, .5 - position.y * .5); gl_Position = vec4(position.xy, 1., 1.); }',
  fragmentShader: `varying vec2 v; uniform vec3 a, b, c; uniform vec2 s; uniform float glow; void main() { vec3 o = v.y < s.x ? mix(a, b, v.y / s.x) : mix(b, c, clamp((v.y - s.x) / (s.y - s.x), 0., 1.));
    if (glow > .5) { float d = length((v - vec2(.82, 1.08)) / vec2(1.2, .9)); vec3 g = mix(vec3(.761, .255, .369), vec3(.592, .157, .373), clamp(d / .38, 0., 1.)); o = mix(o, g, 1. - clamp((d - .38) / .36, 0., 1.)); }
    o += (fract(sin(dot(gl_FragCoord.xy, vec2(12.99, 78.23))) * 43758.5) - .5) / 255.; gl_FragColor = vec4(o, 1.); }` }); const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); q.frustumCulled = false; q.renderOrder = -1000; return q; };
