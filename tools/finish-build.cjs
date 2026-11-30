'use strict';
const fs = require('node:fs');
fs.writeFileSync('dist/.nojekyll', '');
for (const path of ['dist/index.html', 'dist/about/index.html', 'dist/blog/index.html']) {
  if (!fs.existsSync(path)) throw new Error(`Missing required page: ${path}`);
}
