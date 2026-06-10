from fpdf import FPDF
from fpdf.enums import XPos, YPos
import os

PDFS_DIR = os.path.join(os.path.dirname(__file__), "pdfs")
os.makedirs(PDFS_DIR, exist_ok=True)


def clean(text: str) -> str:
    return (text
            .replace("—", "-").replace("–", "-")
            .replace("‘", "'").replace("’", "'")
            .replace("“", '"').replace("”", '"'))


def make_pdf(filename: str, title: str, sections: list[tuple[str, str]]) -> None:
    pdf = FPDF()
    pdf.set_margins(20, 20, 20)
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=20)

    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 12, clean(title), new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 6, "Pervyy Uroven'  |  Educational material  |  For personal use only",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.ln(6)

    for section_title, section_body in sections:
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 9, clean(section_title), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", "", 10)
        pdf.ln(1)
        for para in section_body.strip().split("\n"):
            para = clean(para.strip())
            if not para:
                pdf.ln(3)
                continue
            pdf.multi_cell(170, 5.5, para)
        pdf.ln(4)

    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(120, 120, 120)
    pdf.cell(0, 6, "All content is for educational purposes only.",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

    out_path = os.path.join(PDFS_DIR, filename)
    pdf.output(out_path)
    print(f"Created: {out_path}")


def create_guide_start():
    make_pdf("guide_start_ru.pdf", "Pervyy Uroven': Pervye shagi", [
        ("Vybor platformy", (
            "Esli u vas est' komp'yuter - nachните s PK. Skachayte Steam besplatno i posmotrite razdel "
            "'Besplatnye igry'. Eto ne trebuet pokupki konsoli.\n\n"
            "Smartfon - samyy dostupnyy vkhod: sotni besplatnykh igr bez dopolnitel'nykh zatrat.\n\n"
            "Konsol' (PlayStation, Xbox, Switch) - esli khochetсya prostoty i zakonchennosti opyta."
        )),
        ("Pervye igry bez riska", (
            "Rocket League - besplatno, matchi po 5 minut, pravila ob"yasneny za minutu.\n\n"
            "Epic Games Store - besplatnye igry kazhdуyu nedelyu. Skachayte i probuyте raznyye zhanry.\n\n"
            "Steam - mozhno sortirovat' besplatnye igry po otsenam pol'zovateley."
        )),
        ("Pervye chasy v igre", (
            "Pervyy chas - samyy slozhnyy. Pochti v lyuboy igre. Ne brosayте posle 20 minut.\n\n"
            "Vybirayte legkuyu slozhnost' - eto normal'no i ne vliyaet na kachestvo opyta.\n\n"
            "Chitayte gaidy - net pravila, zapreshchayushchego pol'zovat'sya podskazkami."
        )),
        ("Gde kupit' igry vygodno", (
            "Steam rasprodazhi - iyun' i dekabr'. Skidki 40-90% na tysyachi igr.\n\n"
            "Humble Bundle - nabory igr po tsene odnoy.\n\n"
            "Epic Games Store - besplatnaya igra kazhdуyu nedelyu bez usloviy."
        )),
    ])


def create_top10():
    make_pdf("top10_games_ru.pdf", "Pervyy Uroven': Top-10 dlya nachala", [
        ("Stardew Valley", "Ferma bez stressa. Ideal'nyy pervyy opyt dlya tekh, kto khochet raslаbit'sya. Net dedlaynov, net nakazaniy."),
        ("Portal", "Luchshaya igra-obucheniye: tri chasa postepenno uslozhnayushchikhsya golovolomok."),
        ("What Remains of Edith Finch", "Interaktivnaya istoriya na 2-3 chasa. Blizhe k kino, chem k igre."),
        ("Minecraft (tvorcheskiy rezhim)", "Absolyutnaya svoboda stroitel'stva. Nikakikh pravil, krome vashikh."),
        ("Life is Strange", "Interaktivnyy serial v pyati epizodakh. Resheniya vliyayut na istoriyu."),
        ("Rocket League", "Futbol na mashinakh. Besplatno, matchi po 5 minut, prostye pravila."),
        ("A Short Hike", "Malen'koye, dobroye priklyucheniye na 1-2 chasa. Nichego lishnego."),
        ("Firewatch", "Atmosfernaya istoriya v gorakh. Pyat' chasov, prostoye upravleniye."),
        ("Overcooked! 2", "Kooperativnyy khaos dlya kompanii. Ideal'no dlya tekh, kto khochet igrat' vmeste."),
        ("Undertale", "Neobychnaya rolevaya igra s yumorom. Pervaya RPG dlya tekh, kto ne igral v RPG."),
    ])


def create_glossary():
    make_pdf("glossary_beginner_ru.pdf", "Pervyy Uroven': Slovar' novichka", [
        ("Geymplеy (Gameplay)", "Sam protsess igry - chto vy delaete rukami."),
        ("Mekhanika", "Konkretnoye pravilo ili sistema v igre."),
        ("NPS (NPC)", "Non-Player Character - personazh, upravlyayemyy komp'yuterom."),
        ("Prokachka", "Razvitiye personazha: opyt, novye sposobnosti."),
        ("Sokhraneniye (Save)", "Zapis' progressa. Avto-seyvа - igra sokhryanyaetsya sama."),
        ("Lut (Loot)", "Predmety, kotorye podbirаyete v igre."),
        ("Gayd (Guide)", "Instruktsiya ili podskazka. Normal'no pol'zovat'sya gaydami."),
        ("Patch", "Obnovleniye igry: ispravleniye oshibok, izmeneniye balansa."),
        ("DLC", "Downloadable Content - platnoye dopolneniye k igre."),
        ("Roguelike", "Zhanr, gde vy prokhodite igru zanovo posle kazhdoy smerti."),
        ("Otkrytyy mir", "Igra s bol'shoy kartoy dlya svobodnogo peredvizheniya."),
        ("Khardkor", "Vysokaya slozhnost'. Trebuyet mnogo usiliy i praktiki."),
        ("Farm", "Povtoreniye deystviy dlya nakopleniya resursov."),
        ("Donat", "Pokupki vnutri igry. V chestnykh igrakh - tol'ko vneshny vid."),
        ("Reygrabel'nost'", "Vozmozhnost' prokhodit' igru neskol'ko raz s novym opytom."),
    ])


if __name__ == "__main__":
    create_guide_start()
    create_top10()
    create_glossary()
    print("All PDFs created.")
