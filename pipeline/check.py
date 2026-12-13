"""Vérification : ouvre la page dans Chromium (Playwright), capture des écrans et signale les erreurs JS."""
import asyncio,pathlib
from playwright.async_api import async_playwright
URL=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); errs=[]
        pathlib.Path('screenshots').mkdir(exist_ok=True)
        for name,w,h,hsh in [('dashboard',1440,900,''),('unit',1440,900,'#unit-cas'),('mobile',400,860,'')]:
            pg=await b.new_page(viewport={'width':w,'height':h}); pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(URL+hsh); await pg.wait_for_timeout(1000)
            await pg.screenshot(path=f'screenshots/{name}.png',full_page=name in('dashboard','mobile'))
            print(name,'largeur =',await pg.evaluate('document.documentElement.scrollWidth'))
        print('erreurs JS :',errs or 'aucune'); await b.close()
asyncio.run(main())
