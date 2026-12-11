# Qərar jurnalı

1. **Dənəvərlik:** bir fact sətri bir bilet əməliyyatıdır (25 000 sətir), ayrı-ayrı biletlər deyil; quantity bir əməliyyatın bilet sayıdır. Aylıq aqreqasiyanı rədd etdim, çünki detallı film və tamaşaçı analizi itərdi.
2. **Surroqat açar:** person_key hər versiyaya ayrıca verilir. person_id-ni PK kimi rədd etdim: 800 tamaşaçı üçün 842 versiya var.
3. **SCD 2:** yarıaçıq tarix intervalı [valid_from, valid_to) ilə tarixçə saxlanılır. SCD 1 tarixçəni itirir; Nərimanov üzrə cari filialla hesablanan gəlir tarixi filialdan 6881.32 çoxdur. Eyni gündə son mənbə sətri qalır; dəyişməyən atribut üçün versiya yaranmır (47 dəyişiklik sətrindən 42 əlavə versiya).
4. **DENSE_RANK:** eyni gəlirli filmlərə eyni yer verilir və sıra boşluğu yaranmır. ROW_NUMBER bərabər gəlirləri süni ayırardı. Top 3 gəlir səviyyəsi üçün 11 ayda 33 nəticə alındı.
5. **Pul:** qəpik vahidində tam ədəd; float aqreqasiyasını rədd etdim ki, toplamada yuvarlaqlaşdırma xətası olmasın. Gəlir quantity × item price; generator ayrıca ödəniş sütunu vermir.
6. **Filial:** faktın filialı hadisənin baş verdiyi yerdir. SCD müqayisəsi isə tamaşaçının tarixi və cari aid olduğu filialı müqayisə edir; bunlar müxtəlif biznes anlayışlarıdır.
