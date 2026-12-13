import React from "react";
import {AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, useVideoConfig} from "remotion";
import {loadFont} from "@remotion/fonts";
import * as THREE from "three";
import {Scene3D} from "./Scene3D";
import {makeCamera, setCamera} from "./camera";
import {buildModel} from "./model";
import {Penutup} from "./Penutup";

for (const w of ["500", "600", "700"]) {
  loadFont({family: "M", url: staticFile(`montserrat-latin-${w}-normal.woff2`), weight: w});
}

export const C = {deep: "#354B49", turq: "#28CDBD", mint: "#E8F8F6", silver: "#54665D"};
export const END = 38.5; // penutup mulai
export const TOTAL = 42.5;

const cl = (a: number, b: number, x: number) => Math.max(0, Math.min(1, (x - a) / (b - a)));
const eo = (x: number) => 1 - Math.pow(1 - x, 3);

// titik 3D → piksel layar (kamera sama dengan kanvas)
const ref = buildModel();
const pcam = makeCamera(1080 / 1920);
function toPx(v: THREE.Vector3, t: number) {
  setCamera(pcam, t);
  const p = v.clone().project(pcam);
  return {x: (p.x * 0.5 + 0.5) * 1080, y: (-p.y * 0.5 + 0.5) * 1920};
}

type Cap = {a: number; b: number; node: React.ReactNode};
const K: React.FC<{children: React.ReactNode}> = ({children}) => (
  <b style={{background: C.turq, padding: "0 .18em", borderRadius: 10, fontWeight: 700}}>{children}</b>
);
const CAPS: Cap[] = [
  {a: 0.3, b: 6.0, node: <>Satu gigi depan hilang.<br />Bisa diganti dalam<br /><K>satu kunjungan</K>?</>},
  {a: 6.15, b: 11.0, node: <>Pada kondisi yang<br />sesuai, bisa. Salah satu<br />pilihannya adalah<br /><K>jembatan fiber</K>.</>},
  {a: 11.15, b: 21.0, node: <><K>Serat penguat</K> direkatkan<br />di belakang dua gigi<br />di sebelah celah.</>},
  {a: 21.15, b: 30.0, node: <>Di atas serat ini, dokter<br />membentuk <K>gigi pengganti</K><br />langsung di mulut.</>},
  {a: 30.15, b: 36.0, node: <>Bentuknya dirapikan,<br />lalu dokter memeriksa<br /><K>gigitannya</K>.</>},
  {a: 36.15, b: END, node: <>Apakah <K>jembatan fiber</K><br />cocok untuk Anda?</>},
];

const Caption: React.FC<{t: number}> = ({t}) => (
  <>
    {CAPS.map((c, i) => {
      const k = Math.min(cl(c.a, c.a + 0.35, t), 1 - cl(c.b - 0.25, c.b, t));
      if (k <= 0) return null;
      return (
        <div
          key={i}
          style={{
            position: "absolute", left: 70, right: 70, top: 380, textAlign: "center",
            font: "700 60px/1.3 M", color: C.deep, opacity: k,
            transform: `translateY(${(1 - eo(cl(c.a, c.a + 0.35, t))) * 18}px)`,
          }}
        >
          {c.node}
        </div>
      );
    })}
  </>
);

const chip: React.CSSProperties = {
  position: "absolute", font: "700 38px/1 M", background: "#fff", color: C.deep,
  padding: "16px 24px 18px", borderRadius: 16, whiteSpace: "nowrap", boxShadow: "0 6px 18px rgba(53,75,73,.12)",
};

// penunjuk kecil ke celah (dari bawah)
const Pointer: React.FC<{t: number}> = ({t}) => {
  const k = Math.min(cl(1.0, 1.4, t), 1 - cl(5.5, 5.9, t));
  if (k <= 0) return null;
  const p = toPx(ref.gapLow, t);
  const L = 120;
  const bob = 6 * Math.sin(t * 3);
  return (
    <svg width={1080} height={1920} style={{position: "absolute", inset: 0, opacity: k}}>
      <line x1={p.x} y1={p.y + 26 + bob} x2={p.x} y2={p.y + 26 + L + bob} stroke={C.deep} strokeWidth={5} strokeLinecap="round" />
      <path d={`M ${p.x - 18} ${p.y + 44 + bob} L ${p.x} ${p.y + 18 + bob} L ${p.x + 18} ${p.y + 44 + bob}`} fill="none" stroke={C.deep} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  );
};

// label "Serat penguat" dengan satu garis penunjuk
const FiberLabel: React.FC<{t: number}> = ({t}) => {
  const k = Math.min(cl(16.4, 16.8, t), 1 - cl(20.6, 21.0, t));
  if (k <= 0) return null;
  const p = toPx(ref.fiberMid, t);
  const ly = p.y + 250;
  return (
    <>
      <svg width={1080} height={1920} style={{position: "absolute", inset: 0, opacity: k}}>
        <circle cx={p.x} cy={p.y} r={9} fill={C.deep} />
        <line x1={p.x} y1={p.y} x2={p.x} y2={ly} stroke={C.deep} strokeWidth={4} />
      </svg>
      <div style={{...chip, left: p.x, top: ly, transform: "translate(-50%,0)", opacity: k}}>Serat penguat</div>
    </>
  );
};

// perbandingan sebelum / sesudah, sudut dan jarak kamera sama
const CA = 33.7, CB = 36.2;
const Compare: React.FC<{t: number}> = ({t}) => {
  const k = Math.min(cl(CA, CA + 0.35, t), 1 - cl(CB - 0.3, CB, t));
  if (k <= 0) return null;
  const panel = (top: number, mode: "before" | "after", label: string) => (
    <div style={{position: "absolute", left: 40, top, width: 1000, height: 560, borderRadius: 28, overflow: "hidden", background: C.mint, boxShadow: "0 8px 24px rgba(53,75,73,.12)"}}>
      <Scene3D t={t} width={1000} height={560} mode={mode} compare />
      <div style={{...chip, left: 28, top: 26, background: mode === "after" ? C.turq : "#fff"}}>{label}</div>
    </div>
  );
  return (
    <AbsoluteFill style={{background: C.mint, opacity: k}}>
      {panel(700, "before", "Sebelum")}
      {panel(1290, "after", "Sesudah")}
    </AbsoluteFill>
  );
};

export const JembatanFiber: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const endK = cl(END - 0.35, END, t);
  return (
    <AbsoluteFill style={{background: C.mint, fontFamily: "M"}}>
      {t < END && <Scene3D t={t} width={1080} height={1920} />}
      <div style={{position: "absolute", left: 0, right: 0, top: 0, height: 860, background: `linear-gradient(${C.mint} 0%, ${C.mint}F0 62%, ${C.mint}00 100%)`}} />
      <Pointer t={t} />
      <FiberLabel t={t} />
      <Compare t={t} />
      <Caption t={t} />
      <Img src={staticFile("logo.png")} style={{position: "absolute", left: 72, top: 262, height: 72, opacity: 1 - endK}} />
      <Sequence from={Math.round((END - 0.35) * fps)}>
        <AbsoluteFill style={{opacity: endK}}>
          <Penutup pesan={["Dokter akan memeriksa", "gigi penyangga dan gigitan", "Anda terlebih dahulu."]} />
        </AbsoluteFill>
      </Sequence>
      <Audio src={staticFile("room.wav")} volume={1} />
      <Audio src={staticFile("narasi.wav")} volume={1} />
      <Sequence from={Math.round(1.1 * fps)}><Audio src={staticFile("sfx_pop.mp3")} volume={0.45} /></Sequence>
      <Sequence from={Math.round(16.2 * fps)}><Audio src={staticFile("sfx_click.mp3")} volume={0.5} /></Sequence>
      <Sequence from={Math.round(36.1 * fps)}><Audio src={staticFile("sfx_shimmer.mp3")} volume={0.35} /></Sequence>
    </AbsoluteFill>
  );
};
