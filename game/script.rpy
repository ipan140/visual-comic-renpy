# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("aku")
define r = Character("Rena")
define c = Character("Cika")
define d = Character("Dina")
define y = Character("yuka")
image rena2:
    "rena.png"
image cika2:
    "cika.png"
image dina2:
    "dina.png"
image yuka2:
    "yuka.png"    
# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg-depan-sekolah
    with dissolve

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.
    # This ends the game.
    "Pagi hari Saat Disekolah"


    show rena
    with dissolve
    r "halo Cia"
    r "selamat pagi"
    e "selamat pagi juga Rena"

    hide rena 
    show cika
    with dissolve
    c "halo Cia dan rena"
    c "selamat pagi"
    e "selamat pagi juga Cika"
    
    
    hide cika
    show rena
    with dissolve
    r "selamat pagi cika"

    hide cika 
    hide rena 

    "Kita bersama bertemu di depan sekolah"

    with dissolve
    show rena2 at left
    hide rena
    show cika2 at right
    hide cika

    c "tumben kita ketemu di depan sekolah"
    e "iya ya mungkin tak disangka aja"
    r "yuk kekelas keburutelat ni"
    

    hide cika 
    hide rena 
    
    "sesaat menuju ke kelas tidak sengaja bertemu "

    scene kelas2
    show dina
    with dissolve
    d "halo Cia, cika, dan rena"
    d "selamat pagi"

    with dissolve

    show rena2 at left
    hide dina
    hide rena
    show cika2 at right
    hide cika

    c "halo dina selamat pagi"
    e "halo din selamat pagi"
    r "halo juga dina selamat pagi"

    hide rena2
    hide cika2
    show dina
    with dissolve
    d "tumben ni kok agak nelat"
    d "kalian habis main sampai larutka"

    show rena2 at left
    hide rena
    show cika2 at right
    hide cika

    c "iyani kami kemarin main sambil kerjain tugas kelompok si"
    e "heheh iya kami kerjakelompok kok"
    r "dih padahal yang bikin larut cika"
    c "hehe kamu sih kemarin ngak mau ngalah"

    hide rena2
    hide cika2
    hide dina
    show yuka
    with dissolve
    y "halo semua tumben kalian kumpul bareng"
    y "ada yang ulang tahun ka? "

    with dissolve
    show rena2 at left
    hide dina
    hide rena
    show cika2 at right
    hide cika
    hide yuka

    c "halo yuka selamat pagi"
    e "halo yuka selamat pagi"
    r "halo juga yuka selamat pagi"
    c "iyani si rena habis ulta jadinya kita bikin rencara makan makan biar di traktir"
    r "dih bohong kau enggak ini cuman ngak sengaja aja kita kumpul"

    hide rena2
    hide cika2
    hide dina
    show yuka
    with dissolve
    y "hehe canda doang kok"
    y "gimana tugas kelompok kalian aman ka"

    with dissolve
    show rena2 at left
    hide dina
    hide rena
    show cika2 at right
    hide cika
    hide yuka

    c "jelas sudah dong siapa lagi yang garap"
    e "udah kok yuk"
    r "dih ngaca lu aja malah main game"
    c "hehe iya juga si tapi kan aku bantuin"
    r "cih bantuin main game ka"
    e "udah-udah jan berantem"
    e "gimana kelompok mu yuk"

    hide rena2
    hide cika2
    hide dina
    show yuka
    with dissolve
    y "sama Ci udah kok aman"
    y "kan ada si yuka kelompok"
    y "gimana yuk"


    show yuka2 at left
    hide yuka
    show dina2 at right
    with dissolve
    d "Yoi yuk"
    d "jelas kita kan team kompak"
    y "yoi ya udah kita duluan ya udah ada guruni"
    d "lanjut nantik aja di kantin"

    with dissolve
    show rena2 at left
    hide dina2
    hide yuka2 
    hide dina
    hide rena
    show cika2 at right
    hide cika
    hide yuka

    c "yoi join ya nantik dibayarain rena makan"
    r "dih lu aja yang bayarin makan semuanya"
    c "hehehe"

    hide cika2 
    hide rena2 
    "sehabis waktu kelas kamipun memutuskan ke kantin"

    scene kantin2
    e "huu akhirnya dapet juga tempatnya"
    return