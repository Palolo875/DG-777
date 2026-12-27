import asyncio, pathlib
from playwright.async_api import async_playwright
L = pathlib.Path("/workspace/work/a5/dg-run/livrable")
URL = "file://" + str(L / "inscription.html")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2, is_mobile=True, has_touch=True, locale="fr-FR")
        pg = await ctx.new_page()
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type=="error" and errs.append(m.text))
        await pg.goto(URL)
        await pg.screenshot(path=str(L/"capture-390-premier-ecran.png"))
        await pg.screenshot(path=str(L/"capture-390-page-entiere.png"), full_page=True)
        # accessible names
        for name in ["Prénom de l'élève","Nom de l'élève"]:
            assert await pg.get_by_label(name, exact=True).count()==1, name
        assert await pg.get_by_role("group", name="Date de naissance").count()==1
        assert await pg.get_by_role("group", name="Instrument").count()==1
        # empty submit -> errors
        await pg.get_by_role("button", name="Continuer").click()
        print("title err:", await pg.title())
        print("errors:", await pg.locator("#errlist li").all_inner_texts())
        await pg.screenshot(path=str(L/"capture-390-erreurs.png"), full_page=True)
        # too young
        await pg.get_by_label("Prénom de l'élève").fill("Nadia")
        await pg.get_by_label("Nom de l'élève", exact=True).fill("Ekwalla")
        await pg.fill("#jour","3"); await pg.fill("#mois","5"); await pg.fill("#annee","2022")
        await pg.get_by_role("radio", name="Violon").check()
        await pg.get_by_role("button", name="Continuer").click()
        print("age err:", await pg.locator("#errlist li").all_inner_texts())
        await pg.fill("#annee","2016"); await pg.dispatch_event("#annee","input")
        print("age:", await pg.text_content("#age"))
        await pg.get_by_role("button", name="Continuer").click()
        print("step2 title:", await pg.title())
        await pg.wait_for_timeout(2300)
        print("violon full visible:", await pg.is_visible("#full"))
        await pg.screenshot(path=str(L/"capture-390-violon-complet.png"), full_page=True)
        await pg.get_by_role("button", name="Choisir un autre instrument").click()
        await pg.get_by_role("radio", name="Piano").check()
        await pg.get_by_role("button", name="Continuer").click()
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=str(L/"capture-390-chargement.png"))
        await pg.wait_for_timeout(1800)
        await pg.get_by_role("radio", name="Samedi 9 h-10 h").check()
        assert await pg.get_by_role("group", name="Créneau").count()==1
        await pg.screenshot(path=str(L/"capture-390-etape2.png"), full_page=True)
        await pg.get_by_role("button", name="Continuer").click()
        await pg.get_by_label("Nom du parent", exact=True).fill("Paul Ekwalla")
        await pg.get_by_label("Téléphone", exact=True).fill("6 91 23 45 6")
        await pg.get_by_label("J'accepte le règlement de l'école").check()
        await pg.get_by_role("button", name="Envoyer l'inscription").click()
        print("tel err:", await pg.locator("#errlist li").all_inner_texts())
        await pg.get_by_label("Téléphone", exact=True).fill("+237 6 91 23 45 67")
        assert await pg.get_by_label("E-mail (facultatif)", exact=True).count()==1
        await pg.screenshot(path=str(L/"capture-390-etape3.png"), full_page=True)
        await pg.get_by_role("button", name="Envoyer l'inscription").click()
        await pg.wait_for_timeout(1800)
        print("done title:", await pg.title())
        print(await pg.inner_text("#done"))
        await pg.screenshot(path=str(L/"capture-390-confirmation.png"), full_page=True)
        # back button on confirmation stays
        await pg.go_back(); await pg.wait_for_timeout(200)
        print("after back, done visible:", await pg.is_visible("#done"))
        print("overflow x:", await pg.evaluate("document.documentElement.scrollWidth"))
        print("JS errors:", errs)
        await b.close()
asyncio.run(main())
