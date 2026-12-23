module.exports = {
  content: [
    './*.html',
    './{blog,fr,es,de,it,nl,ja,zh}/**/*.html',
    './assets/js/**/*.js',
    './scripts/**/*.py',
  ],
  theme: {
    extend: {
      colors: {
        ink: '#031A2B',
        ocean: { DEFAULT: '#0B7291', dark: '#06243A', light: '#E8F4F7' },
        gold: { DEFAULT: '#FF653D', dark: '#E5532D' },
      },
      fontFamily: {
        sans: ['Barlow', '"Barlow Fallback"', 'system-ui', 'sans-serif'],
        display: ['"Barlow Condensed"', '"Barlow Condensed Fallback"', 'Barlow', 'sans-serif'],
      },
    },
  },
};
