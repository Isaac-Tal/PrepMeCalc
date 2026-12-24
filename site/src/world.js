// Loaded after the page is readable: the 3D engine and every scene.
import { makers as rooms } from './scenes/index.js';
import home from './scenes/home.js';

export { Stage } from './stage.js';
export const makers = { ...rooms, home };
