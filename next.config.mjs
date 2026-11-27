const trace = 'https://www.spetrace.com';
const section = trace + '/research/semantic-field-science';
const spanish = trace + '/es/research/semantic-field-science';
const archive = trace + '/research-assets/semantic-field-science';
const originals = [
  'Documento_Fundacional_MCSH.pdf',
  'Burbuja_Sintetica_Caso_Estudio.pdf',
  'Burbuja_Sintetica_Caso_Estudio.md',
  'Burbuja_Sintetica_Caso_Estudio_PRINT.md',
  'Burbuja_Sintetica_Caso_Estudio.html',
];

/** @type {import('next').NextConfig} */
const nextConfig = {
  async redirects() {
    const routes = [
      ['/', section],
      ['/about', section],
      ['/privacy', archive + '/archive/privacy-en.html'],
      ['/observatory', spanish + '#observatory'],
      ...['methodology', 'indicators', 'casestudy', 'report-11-3'].map(slug => [
        '/observatory/' + slug, archive + '/archive/observatory-' + slug + '-es.html',
      ]),
      ...originals.map(name => ['/docs/' + name, archive + '/docs/' + name]),
    ];
    return routes.map(([source, destination]) => ({ source, destination, permanent: true }));
  },
};
export default nextConfig;
