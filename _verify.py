import glob,os,asyncio
from playwright.async_api import async_playwright
exe=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
files=sorted(glob.glob('*.html'))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=exe,headless=True)
        total=0
        for f in files:
            for w,h in ((1440,900),(390,844)):
                ctx=await b.new_context(viewport={'width':w,'height':h})
                page=await ctx.new_page()
                errs=[]; page.on('console',lambda m: errs.append(m.text) if m.type=='error' else None); page.on('pageerror',lambda e: errs.append(str(e)))
                await page.route('**/*',lambda r: r.continue_() if r.request.url.startswith('file://') else r.abort())
                await page.goto('file:///'+os.path.abspath(f).replace('\\','/'))
                await page.wait_for_timeout(900)
                ov=await page.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
                miss=await page.evaluate('''()=>{const o=[];document.querySelectorAll('a[href^="#"]').forEach(a=>{const id=decodeURIComponent(a.getAttribute('href').slice(1));if(id&&!document.getElementById(id))o.push(id)});return o}''')
                pill=await page.evaluate("!!document.querySelector('a.book-toc')&&getComputedStyle(document.querySelector('a.book-toc')).display")
                bad=('index.html'!=f and pill=='none')
                total+=1
                if errs or ov>0 or miss or bad: print('ISSUE',f,w,'ov',ov,'miss',miss[:4],'errs',errs[:2],'pill',pill)
                await ctx.close()
        print('checked',total,'pageviews'); await b.close()
asyncio.run(main())
