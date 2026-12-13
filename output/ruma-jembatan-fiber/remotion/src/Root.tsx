import React from "react";
import {Composition} from "remotion";
import {JembatanFiber, TOTAL} from "./Video";

export const RemotionRoot: React.FC = () => (
  <Composition id="JembatanFiber" component={JembatanFiber} durationInFrames={Math.round(TOTAL * 30)} fps={30} width={1080} height={1920} />
);
