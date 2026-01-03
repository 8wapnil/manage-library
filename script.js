/**
 * Library Code Loader
 * Fetches raw code files and injects them into the DOM
 * Applies syntax highlighting using Highlight.js
 */

async function loadCode(fileName, elementId) {
    const element = document.getElementById(elementId);
    if (!element) return;

    // Show loading state
    element.textContent = `Loading ${fileName}...`;

    try {
        const response = await fetch(`Code/${fileName}`);
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        const text = await response.text();
        element.textContent = text;
        if (window.hljs) hljs.highlightElement(element);
    } catch (e) {
        handleError(element, fileName, e);
    }
}

async function loadSplitCode(fileName, id1, id2, splitLine = 55) {
    const el1 = document.getElementById(id1);
    const el2 = document.getElementById(id2);

    if (el1) el1.textContent = `Loading ${fileName}...`;
    if (el2) el2.textContent = `Waiting for ${fileName}...`;

    try {
        const response = await fetch(`Code/${fileName}`);
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);

        const text = await response.text();
        const lines = text.split('\n');

        // Split content
        const part1 = lines.slice(0, splitLine).join('\n');
        const part2 = lines.slice(splitLine).join('\n');

        if (el1) {
            el1.textContent = part1;
            if (window.hljs) hljs.highlightElement(el1);
        }
        if (el2) {
            el2.textContent = part2;
            if (window.hljs) hljs.highlightElement(el2);
        }

    } catch (e) {
        if (el1) handleError(el1, fileName, e);
    }
}

function handleError(element, fileName, error) {
    console.error("Failed to load code:", error);
    element.textContent = `# Error loading ${fileName}\n# Error: ${error.message}`;
}

// Initialize on load
window.addEventListener('DOMContentLoaded', () => {
    // Split Python code across two pages (approx 50 lines per page)
    loadSplitCode('library_system.py', 'python-code-p1', 'python-code-p2', 50);

    loadCode('setup.sql', 'sql-code');
});
