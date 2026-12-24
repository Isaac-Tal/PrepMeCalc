// The studio every sculpture stands in: camera, light, shadows, and how the subject is framed beside the text.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const ease = (t) => ((t = clamp(t)), t * t * t * (t * (6 * t - 15) + 10));
export const phase = (s, i) => ease(s - i);
export const span = (t, a, b) => ease((t - a) / (b - a));
export const keys = (s, list) => {
  const i = Math.min(list.length - 1, Math.max(0, Math.floor(s))), j = Math.min(list.length - 1, i + 1), t = ease(s - i);
  if (Array.isArray(list[i])) return list[i].map((v, k) => lerp(v, list[j][k], t));
  return lerp(list[i], list[j], t);
};
const FOV = 16;

export class Stage {
  constructor(canvas) {
    this.canvas = canvas;
    this.sharp = 2;
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
    this.renderer.setClearColor(0, 0);
    this.renderer.toneMapping = THREE.NeutralToneMapping;
    this.renderer.toneMappingExposure = 1;
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFShadowMap;
    this.scene = new THREE.Scene();
    const pmrem = new THREE.PMREMGenerator(this.renderer);
    this.scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.05).texture;
    this.scene.environmentIntensity = 0.55;
    pmrem.dispose();
    this.camera = new THREE.PerspectiveCamera(FOV, 1, 1, 400);
    const key = (this.key = new THREE.DirectionalLight('#fff3df', 2.6));
    key.castShadow = true;
    key.shadow.mapSize.set(2048, 2048);
    key.shadow.radius = 5;
    key.shadow.bias = -0.0004;
    key.shadow.normalBias = 0.03;
    Object.assign(key.shadow.camera, { left: -11, right: 11, top: 11, bottom: -11, near: 1, far: 35 });
    this.scene.add(key, key.target);
    this.region = { x: 0, y: 0, w: 1, h: 1 };
    this.dir = new THREE.Vector3(-0.55, 1, 0.62).normalize();
  }

  resize(w, h) {
    this.w = w;
    this.h = h;
    this.portrait = w / h < 0.95;
    this.renderer.setPixelRatio(Math.min(devicePixelRatio || 1, this.sharp));
    this.renderer.setSize(w, h, false);
    this.camera.aspect = w / h;
  }

  // Where the subject goes, as fractions of the canvas. Text gets the rest.
  frame(region) {
    this.region = region;
  }

  // cam: { at:[x,y,z], az, el (degrees), w, h (size of what must fit) }
  place(cam, origin = [0, 0, 0]) {
    const r = this.region, tan = Math.tan((FOV * Math.PI) / 360);
    const dist = Math.max(cam.h / (2 * tan * r.h), cam.w / (2 * tan * this.camera.aspect * r.w));
    const az = (cam.az * Math.PI) / 180, el = (cam.el * Math.PI) / 180;
    const at = new THREE.Vector3(...cam.at).add(new THREE.Vector3(...origin));
    const pos = new THREE.Vector3(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el)).multiplyScalar(dist).add(at);
    // Straight down has no "up", so blend towards the way the camera faces.
    const up = new THREE.Vector3(-Math.sin(az) * Math.sin(el), Math.cos(el), -Math.cos(az) * Math.sin(el));
    return { pos, at, up };
  }

  look({ pos, at, up }) {
    const c = this.camera, r = this.region;
    c.position.copy(pos);
    c.up.copy(up);
    c.lookAt(at);
    const dx = r.x + r.w / 2 - 0.5, dy = r.y + r.h / 2 - 0.5;
    c.setViewOffset(this.w, this.h, -dx * this.w, -dy * this.h, this.w, this.h);
    this.key.target.position.copy(at);
    this.key.position.copy(at).addScaledVector(this.dir, 24);
  }

  render() {
    this.renderer.render(this.scene, this.camera);
  }
}

// --- materials and small builders shared by the scenes ---

export const matte = (color, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.72, metalness: 0, ...extra });
export const glazed = (color, extra = {}) => new THREE.MeshPhysicalMaterial({ color, roughness: 0.38, clearcoat: 0.6, clearcoatRoughness: 0.25, ...extra });
export const metal = (color, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.32, metalness: 0.85, ...extra });

export function solid(geo, mat) {
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = m.receiveShadow = true;
  return m;
}

export function catcher(shade, opacity = 0.42, size = 60) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.ShadowMaterial({ color: shade, opacity }));
  m.receiveShadow = true;
  return m;
}
export function floor(shade, y = 0, opacity) {
  const m = catcher(shade, opacity);
  m.rotation.x = -Math.PI / 2;
  m.position.y = y;
  return m;
}

const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), P = new THREE.Vector3(), S = new THREE.Vector3(), A = new THREE.Vector3(), B = new THREE.Vector3();
const Y = new THREE.Vector3(0, 1, 0);

// A bendable rod: a chain of short cylinders laid along any curve.
export class Strand {
  constructor(n, radius, mat) {
    this.n = n;
    this.r = radius;
    const geo = new THREE.CylinderGeometry(1, 1, 1, 12);
    this.mesh = new THREE.InstancedMesh(geo, mat, n);
    this.mesh.castShadow = this.mesh.receiveShadow = true;
    this.mesh.frustumCulled = false;
  }
  // fn(u) returns [x,y,z] for u in 0..1; only the part from a to b is drawn.
  set(fn, a = 0, b = 1, k = 1) {
    const { mesh, n } = this, r = this.r * k;
    mesh.visible = b - a > 1e-4 && k > 0.01;
    if (!mesh.visible) return;
    A.fromArray(fn(a));
    for (let i = 0; i < n; i++) {
      B.fromArray(fn(lerp(a, b, (i + 1) / n)));
      P.copy(A).add(B).multiplyScalar(0.5);
      const len = A.distanceTo(B);
      if (len > 1e-6) Q.setFromUnitVectors(Y, S.copy(B).sub(A).divideScalar(len));
      M.compose(P, Q, S.set(r, Math.max(len, 1e-5) + (n > 1 ? r * 0.25 : 0), r));
      mesh.setMatrixAt(i, M);
      A.copy(B);
    }
    mesh.instanceMatrix.needsUpdate = true;
  }
}

// Many copies of one thing, each flying between its own poses. A pose is [x,y,z, rx,ry,rz, scale].
export class Swarm {
  constructor(geo, mat, n, colors) {
    this.n = n;
    this.mesh = new THREE.InstancedMesh(geo, mat, n);
    this.mesh.castShadow = this.mesh.receiveShadow = true;
    this.mesh.frustumCulled = false;
    this.e = new THREE.Euler();
    this.q2 = new THREE.Quaternion();
    if (colors) colors.forEach((c, i) => this.mesh.setColorAt(i, c));
  }
  // poses: list of functions i -> pose. delay(i, step) in 0..1 staggers, arc lifts the flight.
  update(s, poses, { delay = () => 0, stretch = 0.5, arc = 0 } = {}) {
    const a = Math.min(poses.length - 1, Math.floor(s)), b = Math.min(poses.length - 1, a + 1);
    const { mesh, e, q2 } = this;
    for (let i = 0; i < this.n; i++) {
      const p = poses[a](i), q = poses[b](i);
      const t = a === b ? 0 : ease((s - a - delay(i, a) * stretch) / (1 - stretch));
      const lift = typeof arc === 'function' ? arc(i, a) : arc;
      P.set(lerp(p[0], q[0], t), lerp(p[1], q[1], t) + 4 * t * (1 - t) * lift, lerp(p[2], q[2], t));
      Q.setFromEuler(e.set(p[3], p[4], p[5]));
      Q.slerp(q2.setFromEuler(e.set(q[3], q[4], q[5])), t);
      M.compose(P, Q, S.setScalar(Math.max(1e-4, lerp(p[6] ?? 1, q[6] ?? 1, t))));
      mesh.setMatrixAt(i, M);
    }
    mesh.instanceMatrix.needsUpdate = true;
  }
}

export function rng(seed) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
export { THREE };
