"""Arabic names for players shown on line-up banners. Unknown names stay in Latin letters."""
AR = {
# Zamalek
"Mohamed Awad": "محمد عواد", "Omar Gaber": "عمر جابر", "Mohamed Ismail": "محمد إسماعيل", "Mahmoud Hamdi": "الونش",
"Ahmed Fatouh": "أحمد فتوح", "Abdallah El-Said": "عبد الله السعيد", "Oday Dabbagh": "عدي الدباغ", "Mohamed Shehata": "محمد شحاتة",
"Mohammed Hamad": "محمد حمد", "Chico Banza": "شيكو بانزا", "Ahmed Sherif": "أحمد شريف", "Mahmoud Bentayg": "محمود بنتايك",
"Mahmoud Gehad": "محمود جهاد", "Hossam Ashraf": "حسام أشرف", "Ahmed Esho": "أحمد عيشو", "Mohamed El Sayed": "محمد السيد",
"Mahdi Soliman": "مهدي سليمان", "El Sayed Osama": "السيد أسامة", "Mohamed Farag": "محمد فرج", "Ahmed Rabia": "أحمد ربيع",
"Naser Mansi": "ناصر منسي",
# Young Africans
"Abdutwalib Mshery": "مشيري", "Kouassi Yao": "كواسي ياو", "Ibrahim Hamad": "إبراهيم حمد", "Dickson Job": "ديكسون جوب",
"Mohamed Hussein": "محمد حسين", "Housseine Zakouani": "زاكواني", "Duke Abuya": "ديوك أبويا", "Mudathir Yahya": "مدثر يحيى",
"Stephane Aziz Ki": "عزيز كي", "Peter Shalulile": "شالوليلي", "Clement Mzize": "مزيزي",
}

def ar(name):
    return AR.get(name, name)
