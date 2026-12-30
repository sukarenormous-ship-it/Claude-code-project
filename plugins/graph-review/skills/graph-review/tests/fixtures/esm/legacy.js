function legacyGlobal() { return 1 }
if (typeof module !== "undefined") { module.exports = { legacyGlobal } }
