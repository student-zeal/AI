const puppeteer = require('puppeteer');
const fs = require('fs');

(async () => {
    console.log("Starting Puppeteer...");
    const browser = await puppeteer.launch({ headless: "new" });
    const page = await browser.newPage();
    
    // Log all console output from the web page
    page.on('console', msg => console.log('FRONTEND CONSOLE:', msg.text()));
    page.on('pageerror', err => console.error('FRONTEND ERROR:', err.message));
    page.on('requestfailed', request => {
        console.log(`REQUEST FAILED: ${request.url()} - ${request.failure().errorText}`);
    });

    try {
        console.log("Navigating to React app...");
        await page.goto('http://localhost:5174', { waitUntil: 'networkidle2' });

        console.log("Selecting file...");
        const fileInput = await page.$('input[type="file"]');
        if (!fileInput) {
            console.log("File input NOT FOUND!");
        } else {
            const testImg = "c:\\Users\\PRATHAMESH\\OneDrive\\Desktop\\Ai\\Dataset\\test\\images\\0521_adhar_jpg.rf.72e13b4a4ab63197d7bab138671ba17c.jpg";
            if (fs.existsSync(testImg)) {
                await fileInput.uploadFile(testImg);
                console.log("File uploaded via Puppeteer.");
            } else {
                console.log("Test image does not exist:", testImg);
            }
        }

        console.log("Waiting for backend response and UI update...");
        await new Promise(r => setTimeout(r, 5000));

        let bodyHTML = await page.evaluate(() => document.body.innerHTML);
        if (bodyHTML.includes("AI Extraction Failed")) {
            console.log("Found error message on screen!");
        } else {
            console.log("Page updated without alert errors.");
        }

    } catch (e) {
        console.error("Test failed:", e);
    } finally {
        await browser.close();
        console.log("Done.");
    }
})();
