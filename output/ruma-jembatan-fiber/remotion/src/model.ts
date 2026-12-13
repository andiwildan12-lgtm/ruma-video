// Model 3D rahang atas bagian depan untuk video jembatan fiber (FRC) direk.
// Satu model dipakai sepanjang video. Gigi 21 (seri tengah kiri pasien) hilang;
// dari depan, sisi kiri pasien = sisi kanan layar (x positif).
import * as THREE from "three";

const cl = (a: number, b: number, x: number) => Math.max(0, Math.min(1, (x - a) / (b - a)));
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const sm = (a: number, b: number, x: number) => {
  const k = cl(a, b, x);
  return k * k * (3 - 2 * k);
};

type Kind = "inc" | "can" | "pre";

// Bentuk mahkota gigi depan: X = lebar, Y = tinggi (0 leher gigi → h ujung gigi), Z = tebal (+ = bibir)
function toothGeo(w: number, h: number, d: number, kind: Kind) {
  const g = new THREE.SphereGeometry(1, 128, 96);
  const p = g.attributes.position;
  const v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    const {x, y, z} = v;
    const u = (y + 1) / 2;
    const a = Math.atan2(z, x);
    const n = 2.8;
    const se = 1 / Math.pow(Math.pow(Math.abs(Math.cos(a)), n) + Math.pow(Math.abs(Math.sin(a)), n), 1 / n);
    const pp = y > 0 ? (kind === "inc" ? 7 : 3) : 2.2;
    const hr = Math.pow(Math.max(0, 1 - Math.pow(Math.abs(y), pp)), 1 / pp);
    let wf: number, tf: number;
    if (kind === "inc") {
      wf = lerp(0.7, 1.0, sm(0, 0.7, u));
      tf = lerp(1.0, 0.24, Math.pow(u, 1.35));
    } else if (kind === "can") {
      wf = u < 0.55 ? lerp(0.72, 1, u / 0.55) : lerp(1, 0.5, (u - 0.55) / 0.45);
      tf = lerp(1.0, 0.5, u);
    } else {
      wf = u < 0.6 ? lerp(0.78, 1, u / 0.6) : lerp(1, 0.72, (u - 0.6) / 0.4);
      tf = lerp(1.0, 0.8, u);
    }
    const len = Math.hypot(x, z) || 1;
    const X = (x / len) * se * hr * wf * (w / 2);
    let Z = (z / len) * se * hr * tf * (d / 2);
    const xn = X / (w / 2);
    Z -= 0.1 * d * xn * xn * (0.7 + 0.3 * Math.tanh((Z * 10) / d));
    let Y = u * h;
    if (kind === "inc") Y -= Math.pow(u, 6) * 0.07 * h * Math.pow(Math.abs(xn), 3);
    p.setXYZ(i, X, Y, Z);
  }
  g.rotateZ(Math.PI); // mahkota menghadap ke bawah (rahang atas)
  g.computeVertexNormals();
  return g;
}

const enamel = (c: string) =>
  new THREE.MeshPhysicalMaterial({
    color: c,
    roughness: 0.3,
    clearcoat: 0.65,
    clearcoatRoughness: 0.22,
    sheen: 0.25,
    sheenColor: new THREE.Color("#FFFFFF"),
    emissive: new THREE.Color("#28CDBD"),
    emissiveIntensity: 0,
  });

// lengkung rahang atas: depan di z positif
const A = 3.0,
  B = 3.5,
  CZ = -0.4;
export const archPt = (th: number) => new THREE.Vector3(A * Math.sin(th), 0, CZ + B * Math.cos(th));
const N = 600;
const ths: number[] = [];
const L: number[] = [0];
for (let i = 0; i <= N; i++) {
  ths.push(-1.6 + (3.2 * i) / N);
  if (i) L.push(L[i - 1] + archPt(ths[i]).distanceTo(archPt(ths[i - 1])));
}
const MID = L[N] / 2;
// sudut lengkung untuk jarak s dari garis tengah (s positif = kiri pasien = kanan layar)
export const thAt = (s: number) => {
  const t = MID + s;
  let i = L.findIndex((v) => v >= t);
  if (i < 1) i = 1;
  const k = (t - L[i - 1]) / (L[i] - L[i - 1]);
  return ths[i - 1] + (ths[i] - ths[i - 1]) * k;
};
export const frameAt = (s: number) => {
  const th = thAt(s);
  const p = archPt(th);
  const tan = archPt(thAt(s + 0.01)).sub(p).normalize();
  const up = new THREE.Vector3(0, 1, 0);
  const out = new THREE.Vector3().crossVectors(tan, up).normalize(); // ke arah bibir
  return {p, tan, up, out};
};

const G = 0.05; // jarak rapat antar gigi
// lebar, tinggi, tebal; urutan dari garis tengah keluar
const SPEC: {code: string; w: number; h: number; d: number; kind: Kind; color: string}[] = [
  {code: "1", w: 0.92, h: 1.18, d: 0.74, kind: "inc", color: "#F6F0E2"},
  {code: "2", w: 0.72, h: 1.0, d: 0.66, kind: "inc", color: "#F3ECDB"},
  {code: "3", w: 0.82, h: 1.1, d: 0.84, kind: "can", color: "#EFE5CE"},
  {code: "4", w: 0.74, h: 0.92, d: 0.88, kind: "pre", color: "#F2EAD8"},
  {code: "5", w: 0.72, h: 0.88, d: 0.88, kind: "pre", color: "#F1E9D6"},
];

export type Tooth = {id: string; s: number; w: number; h: number; d: number; mesh: THREE.Mesh; mat: THREE.MeshPhysicalMaterial};

export type Model = {
  root: THREE.Group;
  teeth: Tooth[];
  gapS: number;
  fiber: THREE.Mesh;
  fiberMat: THREE.MeshStandardMaterial;
  fiberCount: number;
  pontic: THREE.Group;
  ponticMat: THREE.MeshPhysicalMaterial;
  ponticPivot: THREE.Vector3;
  paper: THREE.Mesh;
  paperMat: THREE.MeshStandardMaterial;
  ring: THREE.Mesh;
  ringMat: THREE.MeshBasicMaterial;
  fiberMid: THREE.Vector3;
  gapLow: THREE.Vector3;
};

function place(obj: THREE.Object3D, s: number) {
  const f = frameAt(s);
  obj.position.copy(f.p);
  obj.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(f.tan, f.up, f.out));
}

export function buildModel(): Model {
  const root = new THREE.Group();
  const teeth: Tooth[] = [];
  let gapS = 0;
  for (const side of [-1, 1]) {
    let s = (side * G) / 2;
    SPEC.forEach((sp) => {
      s += (side * sp.w) / 2;
      const id = (side < 0 ? "1" : "2") + sp.code; // FDI: 1x kanan pasien, 2x kiri pasien
      if (id === "21") {
        gapS = s;
      } else {
        const mat = enamel(sp.color);
        const mesh = new THREE.Mesh(toothGeo(sp.w, sp.h, sp.d, sp.kind), mat);
        place(mesh, s);
        root.add(mesh);
        teeth.push({id, s, w: sp.w, h: sp.h, d: sp.d, mesh, mat});
      }
      s += side * (sp.w / 2 + G);
    });
  }

  // gusi: satu massa bergelombang mengikuti leher gigi, papila di antara gigi, lingir di celah 21
  {
    const centers = teeth.map((t) => t.s);
    const gaps: number[] = [];
    const all = [...centers, gapS].sort((a, b) => a - b);
    for (let i = 0; i < all.length - 1; i++) gaps.push((all[i] + all[i + 1]) / 2);
    const NS = 360,
      NV = 90,
      s0 = -5.15,
      s1 = 5.15;
    const pos: number[] = [],
      idx: number[] = [];
    for (let i = 0; i <= NS; i++) {
      const s = s0 + ((s1 - s0) * i) / NS;
      const f = frameAt(s);
      let pap = 0;
      gaps.forEach((g) => (pap = Math.max(pap, Math.exp(-((s - g) ** 2) / 0.012))));
      const ridge = Math.exp(-((s - gapS) ** 2) / 0.09);
      const top = 0.2 + 0.26 * pap + 0.12 * ridge;
      for (let j = 0; j <= NV; j++) {
        const vv = -1.7 + (1.7 + 2.4) * (j / NV); // negatif = sisi lidah/langit-langit; sisi bibir naik sampai keluar layar
        const av = Math.abs(vv);
        // tepi gusi membulat lembut ke leher gigi, lalu naik hampir tegak (tanpa tepi datar)
        const y = av <= 1 ? -top * Math.pow(Math.max(0, 1 - Math.pow(av, 4)), 0.6) : Math.pow(av - 1, 1.15) * 1.35;
        const off = av <= 1 ? vv * 0.62 : Math.sign(vv) * (0.62 + (vv > 0 ? 0.1 : 0.45) * Math.sqrt(av - 1));
        // ujung lengkung (di belakang premolar) menipis membulat, tanpa potongan rata
        let e = Math.max(0, Math.min(1, (5.15 - Math.abs(s)) / 0.7));
        e = e * e * (3 - 2 * e);
        const q = f.p.clone().addScaledVector(f.out, off * (0.3 + 0.7 * e));
        pos.push(q.x, y * e, q.z);
      }
    }
    for (let i = 0; i < NS; i++)
      for (let j = 0; j < NV; j++) {
        const a = i * (NV + 1) + j,
          b = a + 1,
          c = a + NV + 1,
          d = c + 1;
        idx.push(a, b, c, b, d, c);
      }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    g.setIndex(idx);
    g.computeVertexNormals();
    const m = new THREE.Mesh(
      g,
      new THREE.MeshPhysicalMaterial({color: "#EDB3AB", roughness: 0.42, clearcoat: 0.4, clearcoatRoughness: 0.3, sheen: 0.5, sheenColor: new THREE.Color("#FFE3DF"), side: THREE.DoubleSide}),
    );
    root.add(m);
  }
  // langit-langit: kubah tipis di dalam lengkung
  {
    const g = new THREE.SphereGeometry(1, 64, 32, 0, Math.PI * 2, 0, Math.PI / 2);
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({color: "#E7A49D", roughness: 0.5, side: THREE.DoubleSide}));
    m.scale.set(2.35, 1.1, 2.7);
    m.position.set(0, 0.85, -0.2);
    root.add(m);
  }

  // serat penguat: pita tipis di permukaan belakang 11 → melintasi celah → 22
  const t11 = teeth.find((t) => t.id === "11")!;
  const t22 = teeth.find((t) => t.id === "22")!;
  const sA = t11.s - 0.24,
    sB = t22.s + 0.16;
  const FY = -0.6,
    FH = 0.17,
    FT = 0.035;
  const NF = 160;
  const fpos: number[] = [],
    fidx: number[] = [];
  const pts: THREE.Vector3[] = [];
  for (let i = 0; i <= NF; i++) {
    const s = lerp(sA, sB, i / NF);
    const f = frameAt(s);
    // di gigi: menempel di permukaan lidah; di celah: masuk ke tengah calon gigi pengganti
    const onGap = Math.exp(-((s - gapS) ** 2) / 0.06);
    const inward = lerp(0.27, 0.1, onGap);
    const c = f.p.clone().addScaledVector(f.out, -inward);
    c.y = FY;
    pts.push(c);
    for (const [dy, dn] of [
      [-FH / 2, -FT / 2],
      [FH / 2, -FT / 2],
      [FH / 2, FT / 2],
      [-FH / 2, FT / 2],
    ]) {
      const q = c.clone().addScaledVector(f.out, dn);
      q.y += dy;
      fpos.push(q.x, q.y, q.z);
    }
  }
  for (let i = 0; i < NF; i++)
    for (let k = 0; k < 4; k++) {
      const a = i * 4 + k,
        b = i * 4 + ((k + 1) % 4),
        c = a + 4,
        d = b + 4;
      fidx.push(a, c, b, b, c, d);
    }
  const fg = new THREE.BufferGeometry();
  fg.setAttribute("position", new THREE.Float32BufferAttribute(fpos, 3));
  fg.setIndex(fidx);
  fg.computeVertexNormals();
  const fiberMat = new THREE.MeshStandardMaterial({color: "#F4F1E8", roughness: 0.55, emissive: new THREE.Color("#28CDBD"), emissiveIntensity: 0, side: THREE.DoubleSide});
  const fiber = new THREE.Mesh(fg, fiberMat);
  root.add(fiber);
  const fiberMid = frameAt(gapS).p.clone().addScaledVector(frameAt(gapS).out, -0.12);
  fiberMid.y = FY;

  // gigi pengganti: bentuk gigi seri tengah, dibentuk dari komposit di sekitar serat
  const ponticMat = enamel("#F5EEDF");
  const pmesh = new THREE.Mesh(toothGeo(0.92, 1.16, 0.74, "inc"), ponticMat);
  place(pmesh, gapS);
  pmesh.position.y = -0.05;
  const pontic = new THREE.Group();
  const ponticPivot = fiberMid.clone();
  pontic.position.copy(ponticPivot);
  pmesh.position.sub(ponticPivot);
  pontic.add(pmesh);
  root.add(pontic);

  // kertas artikulasi (cek gigitan): pita biru tipis di bawah tepi gigi depan
  const paperMat = new THREE.MeshStandardMaterial({color: "#2F6FD6", roughness: 0.6, transparent: true, opacity: 0, side: THREE.DoubleSide});
  const pp: THREE.Vector3[] = [];
  for (let i = 0; i <= 40; i++) pp.push(frameAt(lerp(-1.6, 1.6, i / 40)).p.clone().setY(0));
  const pg = new THREE.BufferGeometry();
  {
    const pos: number[] = [],
      idx: number[] = [];
    pp.forEach((p, i) => {
      const f = frameAt(lerp(-1.6, 1.6, i / 40));
      const a = p.clone().addScaledVector(f.out, 0.5),
        b = p.clone().addScaledVector(f.out, -0.5);
      pos.push(a.x, 0, a.z, b.x, 0, b.z);
      if (i) idx.push((i - 1) * 2, i * 2, (i - 1) * 2 + 1, (i - 1) * 2 + 1, i * 2, i * 2 + 1);
    });
    pg.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    pg.setIndex(idx);
    pg.computeVertexNormals();
  }
  const paper = new THREE.Mesh(pg, paperMat);
  root.add(paper);

  // cincin penanda celah (tipis, di depan lingir)
  const ringMat = new THREE.MeshBasicMaterial({color: "#28CDBD", transparent: true, opacity: 0});
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.022, 12, 96), ringMat);
  const gf = frameAt(gapS);
  ring.position.copy(gf.p).setY(-0.62);
  ring.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(gf.tan, gf.up, gf.out));
  ring.scale.set(1, 1.35, 1);
  root.add(ring);
  const gapLow = gf.p.clone().addScaledVector(gf.out, 0.3).setY(-1.3);

  return {root, teeth, gapS, fiber, fiberMat, fiberCount: fidx.length, pontic, ponticMat, ponticPivot, paper, paperMat, ring, ringMat, fiberMid, gapLow};
}

// keadaan model untuk detik t (semua animasi dari waktu, tanpa animasi sendiri)
export function applyState(m: Model, t: number, mode: "auto" | "before" | "after" = "auto") {
  if (mode === "before") t = 0;
  if (mode === "after") t = 38;
  // cincin celah
  m.ringMat.opacity = 0.85 * cl(1.2, 1.8, t) * (1 - cl(11.5, 12.3, t));
  // serat direkatkan dari 11 → 22
  const lay = sm(12.4, 16.2, t);
  m.fiber.geometry.setDrawRange(0, Math.floor(m.fiberCount * lay / 6) * 6);
  m.fiber.visible = lay > 0.002;
  m.fiberMat.emissiveIntensity = 0.55 * cl(16.2, 16.7, t) * (1 - cl(19.6, 20.6, t));
  // serat tertutup komposit (ikut warna gigi)
  m.fiberMat.color.set("#F4F1E8").lerp(new THREE.Color("#F4EDDD"), cl(26.5, 28.5, t));
  // gigi pengganti tumbuh dari serat
  const grow = sm(21.6, 27.2, t);
  m.pontic.visible = grow > 0.002;
  m.pontic.scale.setScalar(lerp(0.18, 1, grow));
  m.ponticMat.color.set("#FFFDF7").lerp(new THREE.Color("#F5EEDF"), cl(23, 27.5, t));
  // perapian tepi: kilap sesaat
  m.ponticMat.emissiveIntensity = 0.28 * cl(30.2, 30.7, t) * (1 - cl(31.3, 31.9, t));
  // cek gigitan: kertas biru naik menyentuh tepi gigi lalu turun
  const pk = cl(31.9, 32.3, t) * (1 - cl(33.3, 33.7, t));
  m.paperMat.opacity = 0.92 * pk;
  m.paper.visible = pk > 0.002;
  m.paper.position.y = lerp(-1.75, -1.22, Math.sin(Math.PI * cl(31.9, 33.7, t)));
}
