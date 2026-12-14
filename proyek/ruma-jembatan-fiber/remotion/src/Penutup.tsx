// PENUTUP STANDAR Ruma Dental (seragam; satu-satunya tempat WA & alamat). Diterjemahkan dari penutup.html.
import React from "react";
import {Img, staticFile, useCurrentFrame, useVideoConfig} from "remotion";

const C = {deep: "#354B49", turq: "#28CDBD", mint: "#E8F8F6", silver: "#54665D"};

export const Penutup: React.FC<{pesan?: string[]; ig?: string}> = ({pesan = [], ig = "@rumadentalmks"}) => {
  const t = useCurrentFrame() / useVideoConfig().fps;
  let i = 0;
  const el = (): React.CSSProperties => {
    const p = Math.max(0, Math.min(1, (t - 0.1 - 0.22 * i++) / 0.25));
    return {opacity: p, transform: `translateY(${(1 - p) * 14}px)`};
  };
  const row = (label: string, val: string) => (
    <div style={{display: "flex", alignItems: "center", gap: 20, background: "#fff", borderRadius: 18, padding: "18px 22px", ...el()}}>
      <b style={{flex: "none", font: "700 26px/1 M", background: C.turq, padding: "12px 14px", borderRadius: 10, minWidth: 150, textAlign: "center"}}>{label}</b>
      <span style={{font: "600 34px/1.25 M"}}>{val}</span>
    </div>
  );
  return (
    <div style={{position: "absolute", inset: 0, background: C.mint, color: C.deep, fontFamily: "M"}}>
      <div style={{position: "absolute", left: 90, right: 150, top: 330, bottom: 420, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 34}}>
        {pesan.length > 0 && (
          <p style={{margin: 0, font: "700 46px/1.25 M", textAlign: "center", ...el()}}>
            {pesan.map((x, k) => (<React.Fragment key={k}>{k > 0 && <br />}{x}</React.Fragment>))}
          </p>
        )}
        <Img src={staticFile("logo.png")} style={{width: 500, ...el()}} />
        <p style={{margin: "-10px 0 0", font: "600 32px/1.3 M", color: C.silver, textAlign: "center", ...el()}}>Tempat Nyaman untuk Kembali Tersenyum</p>
        <div style={{display: "flex", flexDirection: "column", gap: 18, marginTop: 18, width: "100%", maxWidth: 760}}>
          {row("Instagram", ig)}
          {row("WhatsApp", "0898-7735-463")}
          {row("Alamat", "Jl. Rusa No. 65, Maricaya, Makassar")}
        </div>
      </div>
    </div>
  );
};
