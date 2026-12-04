import React from 'react';
import {Composition} from 'remotion';
import {DateNight} from './DateNight';

export const Root: React.FC = () => (
  <>
    <Composition id="DateNight" component={DateNight} defaultProps={{lang: 'en'}} durationInFrames={1470} fps={30} width={1080} height={1920} />
    <Composition id="DateNightID" component={DateNight} defaultProps={{lang: 'id'}} durationInFrames={1470} fps={30} width={1080} height={1920} />
  </>
);
