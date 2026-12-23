// Run with node tests/test_render.cjs after building index.html.
// Three.js still traverses/culls the scene and runs its real shadow passes.
// Stub only browser APIs and GPU submission. This is not a frame-rate test.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const THREE = require('../assets/three.min.js')
const stub = new Proxy(function () { return stub }, {
    get: (_, key) => ({
        hidden: false, clientWidth: 1280, clientHeight: 840, style: {}, length: 0,
        measureText: () => ({width: 40}), getItem: () => null,
        [Symbol.toPrimitive]: () => 0
    }[key] ?? stub)
})
const document = stub, window = stub, location = {protocol: 'file:'}, localStorage = stub
const requestAnimationFrame = stub, addEventListener = stub, setTimeout = stub, clearTimeout = stub
let nextEnum = 1000
const gl = new Proxy({
    getContextAttributes: () => ({alpha: true}),
    getExtension: () => stub,
    getShaderPrecisionFormat: () => ({precision: 23}),
    getParameter(k) {
        if (k === 7938 || k === gl.VERSION) return 'WebGL 1.0'
        if ([3088, 2978, gl.VIEWPORT, gl.SCISSOR_BOX].includes(k)) return [0,0,1280,840]
        return k === gl.MAX_TEXTURE_SIZE ? 8192 : 16
    },
    createTexture: () => ({}), createBuffer: () => ({}),
    createFramebuffer: () => ({}), createRenderbuffer: () => ({})
}, {
    get(o, k) {
        if (!(k in o)) o[k] = /^[A-Z0-9_]+$/.test(k) ? nextEnum++ : () => {}
        return o[k]
    }
})
let passes
THREE.WebGLRenderer = class extends THREE.WebGLRenderer {
    constructor(options) {
        super({...options, context: gl})
        this.renderBufferDirect = (camera, scene, geometry, material, obj) => {
            if (scene) passes.main++
            else if (obj.layers.mask === 3) passes.fixed++
            else if (obj.layers.mask === 5) passes.moving++
            else assert.fail('Incorrect caster layers ' + obj.layers.mask)
        }
    }
}

const html = fs.readFileSync(__dirname + '/../index.html', 'utf8')
const source = html.split('<script>').at(-1).split('setupMobile();')[0]
eval(source + '\n(' + check.toString() + ')()')

function check() {
    assert(rdy)
    function draw(t) {
        passes = {fixed:0, moving:0, main:0}
        lastShadowTime = -Infinity
        update3D(1/60, t, {state:'roll', ball})
        return passes
    }
    let batches = 0
    for (let j=0; j<18; j++) {
        practiceHole(j)
        const first = draw(0)
        assert(first.fixed && first.moving && first.main)
        const materials = new Set()
        for (const fade of fades) {
            for (const m of fade.mats) {
                assert(!materials.has(m), 'Fade material leaked across props')
                materials.add(m)
            }
        }
        const fixed = new Map()
        scene.traverse(o => {
            if (o.isInstancedMesh && materials.has(o.material)) batches++
            if (o.castShadow && o.layers.mask === 3) fixed.set(o, o.matrixWorld.clone())
        })
        for (let i=1; i<=5; i++) {
            ball.x += 0.25
            const next = draw(i * 0.51)
            assert.equal(next.fixed, 0)
            assert(next.moving && next.main)
            for (const [o, matrix] of fixed) assert(o.matrixWorld.equals(matrix))
        }
        console.log(j+1, first.main, first.fixed, first.moving)
    }
    assert(batches > 18)
    practiceHole(8)
    snd = false
    for (const mode of ['play', 'roll', 'swing']) {
        state = mode
        strokes = 2
        gt = 0.97 * hole.jaw.P - hole.jaw.ph
        ball = {x:hole.jaw.x, y:hole.jaw.y, vx:mode === 'roll' ? 120 : 0, vy:0, rolling:1}
        frame(last + 16)
        assert.equal(state, 'play')
        assert.deepEqual([ball.x, ball.y, strokes], [hole.tee.x, hole.tee.y, 2])
        assert.equal(typeof ball.spawnTime, 'number')
    }
    console.log('PASS: 18 holes, static shadow reuse, independent fades and instancing')
}
