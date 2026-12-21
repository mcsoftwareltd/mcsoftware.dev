import js from "@eslint/js";
import globals from "globals";

export default [
  js.configs.recommended,
  {
    files: ["_toffee/**/*.js", "assets/**/*.js"],
    languageOptions: { sourceType: "script", globals: globals.browser },
  },
  {
    // startAnalytics defines window.gtag before calling it.
    files: ["_toffee/toffee.js"],
    languageOptions: { globals: { gtag: "readonly" } },
  },
  {
    files: ["scripts/**/*.{js,mjs,cjs}"],
    languageOptions: { globals: globals.node },
  },
];
