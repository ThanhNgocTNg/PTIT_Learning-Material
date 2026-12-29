import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {Lesson} from './Lesson';
import {TOTAL} from './base';
registerRoot(() => <Composition id="Lesson" component={Lesson} durationInFrames={TOTAL} fps={30} width={1920} height={1080} />);
