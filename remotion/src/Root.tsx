import React from "react";
import { Composition } from "remotion";
import { HeraldShort, HERALD_FRAMES } from "./videos/herald/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="HeraldShort" component={HeraldShort} durationInFrames={HERALD_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
