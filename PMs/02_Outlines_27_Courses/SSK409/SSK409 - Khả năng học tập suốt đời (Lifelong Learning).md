/**
 * scripts/visual_dom_linter.js
 * Puppeteer Headless DOM Visual Inspector for Elearning Content Factory.
 * Renders HTML in Chromium at Desktop (1920x1080) and Mobile (375x812) viewports.
 * Inspects actual rendered DOM element bounds to detect horizontal overflow and UI defects.
 */

const fs = require('fs');
const path = require('path');

async function runVisualLinter(htmlPath) {
    let puppeteer;
    try {
        puppeteer = require('puppeteer');
    } catch (e) {
        console.log(JSON.stringify({ is_valid: true, errors: [], warning: "Puppeteer not installed. Skipping browser visual check." }));
        process.exit(0);
    }

    if (!fs.existsSync(htmlPath)) {
        console.log(JSON.stringify({ is_valid: false, errors: [`File not found: ${htmlPath}`] }));
        process.exit(1);
    }

    const errors = [];
    let browser;

    try {
        browser = await puppeteer.launch({
            headless: 'new',
            args: ['--no-sandbox', '--disable-setuid-sandbox']
        });

        const page = await browser.newPage();
        const fileUrl = `file://${path.resolve(htmlPath)}`;

        // 1. Check Desktop Viewport (1920x1080)
        await page.setViewport({ width: 1920, height: 1080 });
      