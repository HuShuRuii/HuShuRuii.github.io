(() => {
  const canvas = document.querySelector('.is-home .cover-art [data-contour], .market-contour[data-contour]');
  const context = canvas?.getContext('2d');
  if (!context) return;

  const { width, height } = canvas;
  const field = context.createRadialGradient(705, 345, 30, 610, 500, 650);
  field.addColorStop(0, '#364035');
  field.addColorStop(0.55, '#252f26');
  field.addColorStop(1, '#161e1a');
  context.fillStyle = field;
  context.fillRect(0, 0, width, height);

  // Offset the same folded curve to give the print depth and rhythm.
  for (let strand = 0; strand < 66; strand += 1) {
    const offset = strand - 33;
    context.beginPath();
    context.moveTo(-75, 810 + offset * 10);
    context.bezierCurveTo(
      225, 960 + offset * 12,
      260 + offset * 6, 325 + offset * 12,
      575 + offset * 6, 385 + offset * 5,
    );
    context.bezierCurveTo(
      850 + offset * 8, 454 + offset * 6,
      840 + offset * 13, 195 + offset * 6,
      1170, 32 + offset * 12,
    );
    if (strand === 38) {
      context.strokeStyle = '#e9a788';
      context.lineWidth = 1.8;
    } else {
      const opacity = 0.16 + 0.39 * (1 - Math.abs(offset) / 34);
      context.strokeStyle = `rgba(214, 221, 184, ${opacity})`;
      context.lineWidth = 1.1;
    }
    context.stroke();
  }

  const shadow = context.createLinearGradient(0, 0, 420, 0);
  shadow.addColorStop(0, 'rgba(22, 30, 26, 0.75)');
  shadow.addColorStop(1, 'rgba(22, 30, 26, 0)');
  context.fillStyle = shadow;
  context.fillRect(0, 0, 420, height);
})();
