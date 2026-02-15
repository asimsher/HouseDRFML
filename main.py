# Керектүү китепканаларды импорттоо
from pptx import Presentation
from pptx.util import Inches

# Презентация объектисин түзүү
prs = Presentation()

# --- Слайд 1: Башкы бет ---
slide_layout = prs.slide_layouts[0] # 0 - бул "Title Slide" макети
slide = prs.slides.add_slide(slide_layout)
title = slide.shapes.title
subtitle = slide.placeholders[1]

title.text = "The History of Kyrgyzstan"
subtitle.text = "A Journey Through Time"
# Сүрөттү кошуу
img_path = 'image1.jpg'
left = Inches(0)
top = Inches(2.5)
width = Inches(10)
slide.shapes.add_picture(img_path, left, top, width=width)


# --- Слайд 2: Байыркы тамырлар ---
slide_layout = prs.slide_layouts[5] # 5 - "Blank" макети
slide = prs.slides.add_slide(slide_layout)
# Текст үчүн кутуча кошуу
txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(5), Inches(4))
tf = txBox.text_frame
tf.word_wrap = True

# Баш тема
p = tf.add_paragraph()
p.text = "Ancient Roots"
p.font.bold = True
p.font.size = pptx.util.Pt(32)

# Негизги текст
p = tf.add_paragraph()
p.text = "• Long ago, ancient people lived here. They were called the Sakas and Scythians.\n" \
         "• The first Kyrgyz people had a big empire in Siberia.\n" \
         "• Later, they moved to the beautiful mountains of modern Kyrgyzstan.\n" \
         "• They were strong and brave people who loved freedom."
p.font.size = pptx.util.Pt(20)
# Сүрөттү кошуу
img_path = 'image2.jpg'
slide.shapes.add_picture(img_path, Inches(6), Inches(1.5), height=Inches(4.5))


# --- Слайд 3: Улуу Жибек Жолу ---
slide_layout = prs.slide_layouts[5]
slide = prs.slides.add_slide(slide_layout)
txBox = slide.shapes.add_textbox(Inches(4), Inches(0.5), Inches(5.5), Inches(4))
tf = txBox.text_frame
tf.word_wrap = True
p = tf.add_paragraph()
p.text = "The Great Silk Road"
p.font.bold = True
p.font.size = pptx.util.Pt(32)
p = tf.add_paragraph()
p.text = "• Kyrgyzstan was an important part of the Great Silk Road.\n" \
         "• Many traders from China, Europe, and India traveled through this land.\n" \
         "• They brought silk, spices, new ideas, and different cultures.\n" \
         "• Old cities like Balasagun were big centers for trade."
p.font.size = pptx.util.Pt(20)
img_path = 'image3.jpg'
slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.5), height=Inches(4.5))


# --- Слайд 4: Чоң империялардын курамында ---
slide_layout = prs.slide_layouts[5]
slide = prs.slides.add_slide(slide_layout)
txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(5), Inches(4))
tf = txBox.text_frame
tf.word_wrap = True
p = tf.add_paragraph()
p.text = "Part of Big Empires"
p.font.bold = True
p.font.size = pptx.util.Pt(32)
p = tf.add_paragraph()
p.text = "• In the 19th century, Kyrgyzstan became part of the Russian Empire.\n" \
         "• Later, for 70 years, it was a republic in the Soviet Union (USSR).\n" \
         "• During this time, new cities, schools, and factories were built.\n" \
         "• But Kyrgyz people always kept their language and traditions."
p.font.size = pptx.util.Pt(20)
img_path = 'image4.jpg'
slide.shapes.add_picture(img_path, Inches(6), Inches(1.5), height=Inches(4.5))


# --- Слайд 5: Көз карандысыздык! ---
slide_layout = prs.slide_layouts[5]
slide = prs.slides.add_slide(slide_layout)
txBox = slide.shapes.add_textbox(Inches(4), Inches(0.5), Inches(5.5), Inches(4))
tf = txBox.text_frame
tf.word_wrap = True
p = tf.add_paragraph()
p.text = "Independence!"
p.font.bold = True
p.font.size = pptx.util.Pt(32)
p = tf.add_paragraph()
p.text = "• In 1991, the Soviet Union ended.\n" \
         "• On August 31, 1991, Kyrgyzstan became a free and independent country.\n" \
         "• It was a new beginning for the Kyrgyz people.\n" \
         "• The country got its own flag, anthem, and president."
p.font.size = pptx.util.Pt(20)
img_path = 'image5.jpg'
slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.5), height=Inches(4.5))


# --- Слайд 6: Азыркы Кыргызстан ---
slide_layout = prs.slide_layouts[5]
slide = prs.slides.add_slide(slide_layout)
txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(5), Inches(4))
tf = txBox.text_frame
tf.word_wrap = True
p = tf.add_paragraph()
p.text = "Modern Kyrgyzstan"
p.font.bold = True
p.font.size = pptx.util.Pt(32)
p = tf.add_paragraph()
p.text = "• Today, Kyrgyzstan is a democratic country.\n" \
         "• It is famous for its amazing mountains, nature, and hospitality.\n" \
         "• People keep their old traditions alive, like the World Nomad Games.\n" \
         "• It is a country with a rich history and a bright future."
p.font.size = pptx.util.Pt(20)
img_path = 'image6.jpg'
slide.shapes.add_picture(img_path, Inches(6), Inches(1.5), height=Inches(4.5))


# --- Презентацияны сактоо ---
prs.save("History_of_Kyrgyzstan.pptx")

print("Презентация даяр! 'History_of_Kyrgyzstan.pptx' файлын текшериңиз.")