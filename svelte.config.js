import adapterVercel from '@sveltejs/adapter-vercel';
import adapterStatic from '@sveltejs/adapter-static';
const capacitor = process.env.BUILD_TARGET === 'capacitor';
export default { kit: { adapter: capacitor ? adapterStatic({ fallback: 'index.html', strict: false }) : adapterVercel() } };