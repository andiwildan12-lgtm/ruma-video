// Jalur kamera satu gerakan menerus (detik → posisi & titik bidik).
// Sudut 0 = tampak depan; π = tampak dari belakang (sisi langit-langit). Putaran lewat sisi kiri pasien (sisi celah).
import * as THREE from "three";

const cl = (a: number, b: number, x: number) => Math.max(0, Math.min(1, (x - a) / (b - a)));
const ez = (x: number) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

export const FOV = 28;

export function camAt(t: number) {
  const go = ez(cl(7.0, 11.0, t)); // depan → belakang
  const back = ez(cl(24.0, 29.0, t)); // belakang → depan (lanjut memutar ke arah yang sama)
  const ang = Math.PI * go + Math.PI * back + 0.05 * Math.sin(t * 0.35);
  const atBack = go * (1 - back);
  const swing = Math.sin(Math.PI * go) + Math.sin(Math.PI * back); // saat berputar: mundur sedikit supaya gigi samping tidak terlalu dekat
  const R = lerp(14.0, 10.6, atBack) + 7 * swing - 0.6 * cl(30, 42, t);
  // titik bidik di atas gigi supaya gigi berada di bagian bawah-tengah layar (teks di atas)
  const q = new THREE.Vector3(lerp(0.1, 0.35, atBack), lerp(0.2, 0.0, atBack), lerp(3.0, 2.9, atBack));
  q.lerp(new THREE.Vector3(0, -0.2, 1.0), 0.75 * Math.min(1, swing)); // saat berputar: bidik tengah lengkung
  const elev = lerp(-0.02, -0.2, atBack) - 0.55 * Math.min(1, swing); // dari belakang: sedikit dari bawah, langit-langit terlihat
  const pos = new THREE.Vector3(
    q.x + R * Math.sin(ang) * Math.cos(elev),
    q.y + R * Math.sin(elev),
    q.z + R * Math.cos(ang) * Math.cos(elev),
  );
  return {pos, target: q};
}

export function makeCamera(aspect: number) {
  return new THREE.PerspectiveCamera(FOV, aspect, 0.1, 200);
}

export function setCamera(cam: THREE.PerspectiveCamera, t: number) {
  const {pos, target} = camAt(t);
  cam.position.copy(pos);
  cam.lookAt(target);
  cam.updateMatrixWorld();
  cam.updateProjectionMatrix();
}
