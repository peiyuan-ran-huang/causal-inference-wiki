// Shows a fenced block marked "math" (GitHub's form) as a formula. Reads no file, uses no network.
const { Plugin, loadMathJax, renderMath, finishRenderMath } = require("obsidian");
module.exports = class ReaderMath extends Plugin {
  onload() {
    this.registerMarkdownCodeBlockProcessor("math", async (source, el) => {
      await loadMathJax();
      el.appendChild(renderMath(source.trim(), true));
      await finishRenderMath();
    });
  }
};
