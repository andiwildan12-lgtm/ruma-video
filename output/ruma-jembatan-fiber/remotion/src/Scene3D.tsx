import React, {useMemo} from "react";
import {ThreeCanvas} from "@remotion/three";
import {useThree} from "@react-three/fiber";
import * as THREE from "three";
import {applyState, buildModel} from "./model";
import {FOV, setCamera} from "./camera";

type Mode = "auto" | "before" | "after";

// kamera tetap untuk perbandingan sebelum/sesudah (sudut & jarak sama persis)
export function setCompareCamera(cam: THREE.PerspectiveCamera) {
  cam.position.set(0.15, -0.3, 3.0 + 6.2);
  cam.lookAt(0.15, -0.3, 3.0);
  cam.updateMatrixWorld();
  cam.updateProjectionMatrix();
}

const Inner: React.FC<{t: number; mode: Mode; compare: boolean}> = ({t, mode, compare}) => {
  const m = useMemo(() => buildModel(), []);
  const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  applyState(m, t, mode);
  camera.fov = FOV;
  if (compare) setCompareCamera(camera);
  else setCamera(camera, t);
  return (
    <>
      <hemisphereLight args={["#ffffff", "#c9b8a8", 1.15]} />
      <directionalLight position={[2, 4, 12]} intensity={1.6} />
      <directionalLight position={[-3, 2, -8]} intensity={1.1} />
      <directionalLight position={[0, -6, 4]} intensity={0.35} />
      <primitive object={m.root} />
    </>
  );
};

export const Scene3D: React.FC<{t: number; width: number; height: number; mode?: Mode; compare?: boolean}> = ({
  t,
  width,
  height,
  mode = "auto",
  compare = false,
}) => (
  <ThreeCanvas width={width} height={height} camera={{fov: FOV, near: 0.1, far: 200}} gl={{antialias: true}}>
    <Inner t={t} mode={mode} compare={compare} />
  </ThreeCanvas>
);
