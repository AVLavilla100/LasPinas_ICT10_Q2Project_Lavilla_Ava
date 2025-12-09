from pyscript import document

def generate_info(event=None):
    club = document.getElementById("clubselect").value
    info_box = document.getElementById("info")

    if club == "Home Arts Club":
        info_text = (
            "Focuses on creative arts, crafts, and home-related skills. "
            "Members participate in art contests and DIY projects."
        )

    elif club == "Mathematics Club":
        info_text = (
            "Enhances problem-solving and analytical skills through competitions "
            "and collaborative math challenges."
        )

    elif club == "Broadcasting Club":
        info_text = (
            "Learn media basics, recording, editing, and public speaking. "
            "Members assist with online announcements and productions."
        )

    elif club == "Writer's Club":
        info_text = (
            "Improves storytelling, creative writing, and essay skills. "
            "Members join writing contests and school publications."
        )

    else:
        info_text = "No information available."
    

    info_box.innerHTML = f"<strong>{club}</strong><br>{info_text}"

    