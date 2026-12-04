import React from 'react';
import {Composition} from 'remotion';
import {DateNight} from './DateNight';
import {Showcase} from './Showcase';
import {ryasa, ryeo, total} from './showcaseData';

export const Root: React.FC = () => (
  <>
    <Composition id="DateNight" component={DateNight} defaultProps={{lang: 'en'}} durationInFrames={1470} fps={30} width={1080} height={1920} />
    <Composition id="DateNightID" component={DateNight} defaultProps={{lang: 'id'}} durationInFrames={1470} fps={30} width={1080} height={1920} />
    {(['en','id'] as const).map((l) => <Composition key={'ryasa'+l} id={'Ryasa-'+l} component={Showcase} defaultProps={ryasa(l)} durationInFrames={total(ryasa(l))} fps={30} width={1080} height={1920} />)}
    {(['en','id'] as const).map((l) => <Composition key={'ryeo'+l} id={'Ryeo-'+l} component={Showcase} defaultProps={ryeo(l)} durationInFrames={total(ryeo(l))} fps={30} width={1080} height={1920} />)}
  </>
);
