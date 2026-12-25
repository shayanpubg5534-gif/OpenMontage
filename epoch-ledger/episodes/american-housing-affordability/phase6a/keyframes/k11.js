// K11 · s12a (8:27) · w10 street level at dusk: the 2021 buyer, now the owner, on the porch. The key hangs on its hook,
// the porch lantern is on, a teal flag (under 4%) is raised on the curbside mailbox. One house before the count.
import { THREE, setup, done, std, mesh, box, rbox, contact, noiseTex, woodTex, tex, rng, peep } from './lib.js';
import { house, mailbox, duskWorld } from './s12.js';
const S = await setup({ fov: 30, exposure: 1.0, envIntensity: .2 });
const scene = duskWorld(S, { hemi: .42 }); scene.fog = new THREE.Fog('#5e5a80', 90, 330);
// clapboard siding: horizontal laps with a shadow line under each board
const clap = tex(512, 512, (c, w, h) => { const r = rng(4); c.fillStyle = '#8fa3a6'; c.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 32) { c.fillStyle = 'rgba(30,40,45,.45)'; c.fillRect(0, y + 28, w, 4); c.fillStyle = 'rgba(255,255,255,.07)'; c.fillRect(0, y, w, 6); }
  for (let i = 0; i < 4000; i++) { c.fillStyle = r() < .5 ? 'rgba(0,0,0,.05)' : 'rgba(255,255,255,.04)'; c.fillRect(r() * w, r() * h, 2, 1); } }, [6, 4]);
const trim = std({ color: '#ece7dc', roughness: .7 }), deckW = std({ map: woodTex('#7c6a58', { seed: 9, rep: [6, 1] }), roughness: .85 });
box(64, 46, 40, std({ map: clap, roughness: .85 }), 0, 23, -20, scene);                      // the house body; front wall at z = 0
for (const sg of [-1, 1]) { const rf = box(70, 1.4, 25, std({ map: noiseTex('#3d3a3c', { n: 9000, amp: 14, rep: [6, 3] }), roughness: .9 }), 0, 51.5, -20 + sg * 10.4, scene); rf.rotation.x = sg * .52; }
box(66, 1.6, 2, trim, 0, 46.4, .6, scene);
box(40, 3, 13, deckW, 0, 1.5, 6.5, scene);                                                   // porch deck, top y = 3
box(40.4, .6, 13.4, trim, 0, 2.9, 6.5, scene);
for (const [i, dz] of [[0, 14.5], [1, 17.5]]) box(12, 3 - i * 1.5, 3, std({ color: '#9b958b', roughness: .95 }), 1, (3 - i * 1.5) / 2, dz - 1.5 + i * 0, scene);
mesh(new THREE.PlaneGeometry(12, 70).rotateX(-Math.PI / 2), std({ map: noiseTex('#8e8a82', { n: 9000, amp: 12, rep: [2, 10] }), roughness: .95 }), 1, .03, 52, scene); // path to the curb
// porch roof and ceiling, square posts
box(42, 1.2, 15, std({ color: '#d9d4c8', roughness: .8 }), 0, 30.6, 7.5, scene); box(43, 2, 1, trim, 0, 29.4, 14.6, scene);
for (const x of [-18.5, 18.5]) { box(1.6, 27, 1.6, trim, x, 16.5, 13.4, scene); box(2.4, 1, 2.4, trim, x, 3.5, 13.4, scene); }
// porch rail on the right
box(15, .8, .8, trim, 10.5, 12, 13.4, scene); for (let x = 4; x < 18; x += 1.6) box(.5, 8.4, .5, trim, x, 7.6, 13.4, scene);
// front door with a lit fan light; side window with a warm lamp behind a sheer
box(11, 23, .8, trim, -3, 14.5, .3, scene); box(9, 20.4, .6, std({ color: '#2f4a58', roughness: .45 }), -3, 13.2, .7, scene);
for (const [y, h] of [[8, 6], [16, 6]]) box(7, h, .3, std({ color: '#2a4250', roughness: .5 }), -3, y, 1.05, scene);
mesh(new THREE.CircleGeometry(3.4, 32, 0, Math.PI), std({ color: '#ffd9a0', emissive: '#ffb66a', emissiveIntensity: .7 }), -3, 23.6, .72, scene);
mesh(new THREE.SphereGeometry(.45, 12, 8), std({ color: '#c9a24a', metalness: .9, roughness: .25 }), .4, 12.6, 1.2, scene);   // knob
box(13, 15, .8, trim, -21, 15.5, .3, scene); box(11.4, 13.4, .4, std({ color: '#ffd8a2', emissive: '#ffb46a', emissiveIntensity: .55 }), -21, 15.5, .5, scene);
box(.6, 13.4, .5, trim, -21, 15.5, .8, scene); box(11.4, .6, .5, trim, -21, 15.5, .8, scene);
// key rack by the door: a small oak board, three hooks, one house key hanging
const rack = new THREE.Group(); rbox(5.4, 1.6, .5, .15, std({ map: woodTex('#9a7550', { seed: 2, rep: [1, 1] }), roughness: .6 }), 0, 0, 0, rack);
for (const x of [-1.6, 0, 1.6]) { const hk = mesh(new THREE.TorusGeometry(.32, .08, 8, 16, Math.PI), std({ color: '#b8b2a6', metalness: .9, roughness: .3 }), x, -.85, .45, rack); hk.rotation.z = Math.PI; }
const key = new THREE.Group(); mesh(new THREE.TorusGeometry(.35, .1, 8, 18), std({ color: '#d7b04d', metalness: .9, roughness: .25 }), 0, -.4, 0, key);
box(.28, 1.4, .1, std({ color: '#d7b04d', metalness: .9, roughness: .25 }), 0, -1.45, 0, key); box(.35, .22, .1, std({ color: '#d7b04d', metalness: .9 }), .2, -1.8, 0, key);
key.position.set(-1.6, -.85, .55); rack.add(key); rack.position.set(-12, 17.6, .6); scene.add(rack);
// porch lantern (practical) and its light
const lan = new THREE.Group(); box(1.6, 1.6, .6, std({ color: '#1e1f22', metalness: .6, roughness: .4 }), 0, 0, 0, lan);
box(1.8, 3.2, 1.8, std({ color: '#fff0c8', emissive: '#ffc16a', emissiveIntensity: 1.3 }), 0, -.4, 1.4, lan);
box(2.2, .4, 2.2, std({ color: '#1e1f22', metalness: .6 }), 0, 1.4, 1.4, lan); lan.position.set(5.6, 19.5, .5); scene.add(lan);
const PL = new THREE.PointLight('#ffb25e', 170, 70, 2); PL.position.set(5.6, 18.6, 5.5); PL.castShadow = true; PL.shadow.mapSize.set(2048, 2048); PL.shadow.bias = -.002; scene.add(PL);
const DL = new THREE.PointLight('#ffb25e', 60, 40, 2); DL.position.set(-21, 15, -3); scene.add(DL);   // lamp glow through the window
// planters and shrubs (foliage as clustered low-poly spheres)
const leaf = std({ map: noiseTex('#2f4632', { n: 9000, amp: 22, rep: [2, 2] }), roughness: 1, flatShading: true });
const shrub = (x, z, s, seed) => { const r = rng(seed); for (let i = 0; i < 7; i++) mesh(new THREE.IcosahedronGeometry(s * (.6 + r() * .5), 1), leaf, x + (r() - .5) * s * 1.6, s * (.5 + r() * .5), z + (r() - .5) * s, scene); };
shrub(-12, 17, 2.6, 3); shrub(-26, 16, 3.0, 4); shrub(12.5, 17.5, 2.4, 6); shrub(24, 16, 2.8, 7);
// the owner: the 2021 buyer, on the porch beside the key rack
const P = await peep('owner21_pointing_finger-1', 17.4, { flip: true }); P.position.set(-8.6, 3, 5.4); P.rotation.y = .12; scene.add(P); contact(6, 4, .4, scene, -8.6, 3.02, 5.4);
// curbside mailbox with a teal flag (under 4%)
const MB = mailbox('teal', 1.5); MB.position.set(27, 0, 60); MB.rotation.y = -.75; scene.add(MB); contact(4, 4, .3, scene, 27, .02, 60);
mesh(new THREE.PlaneGeometry(400, 24).rotateX(-Math.PI / 2), std({ map: noiseTex('#3c3e44', { n: 20000, amp: 16, rep: [20, 2] }), roughness: .9 }), 0, .04, 76, scene); // street
box(400, 1, 2, std({ color: '#8b877f', roughness: .95 }), 0, .5, 63.5, scene);                                                           // curb
// neighbours: lit windows down the street
for (const [x, z, ry, sd] of [[-78, -18, .25, 11], [-150, -40, .3, 12], [78, -26, -.2, 13], [150, -60, -.25, 14]]) { const h = house({ wall: ['#cfc6b8', '#c9d0d6', '#d6cbbf', '#bfc8c4'][sd % 4], seed: sd, lit: .7 }); h.scale.setScalar(1.6); h.position.set(x, 0, z); h.rotation.y = ry; scene.add(h); }
S.camera.position.set(26, 10, 104); S.camera.lookAt(-2, 19, 6);
await done(S, 'k11', { badges: ['IL'], dark: true }, { bloom: .28, radius: .45, threshold: .9 });
