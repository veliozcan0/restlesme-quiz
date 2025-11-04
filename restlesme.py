import random
import time
from inputimeout import inputimeout
from questions import question_poolend # type: ignore
from collections import Counter

def find_duplicate_ques(lst):
    counts = Counter(d['question'] for d in lst)
    return {ques: count for ques, count in counts.items() if count > 1}


# Oyuncu sınıfı
class Player:
    def __init__(self, name, is_human=False):
        self.name = name
        self.is_human = is_human
        self.score = 50000
        self.passes_remaining = 3  # İlk aşamadaki toplam pas hakkı
        self.eliminated = False  # Elenmiş oyuncular turnuvada yer almaz

    def __str__(self):
        return f"{self.name} (Puan: {self.score}, Pas: {self.passes_remaining})"

# ---------------- Bidding Sürecinin Fonksiyonları ----------------

def konu_bidding(players, starting_index, round_label):
    """
    Konu aşamasındaki bahis süreci.
    Her oyuncu; bahis yap, pas veya "Restleşiyorum" seçeneklerinden birini tercih ediyor.
    Yapılan bahisler oyuncuların kasasından düşülüyor.
    """
    # Her oyuncunun o soruya ait bahisini tutan sözlük (başlangıçta None)
    current_bets = {p: None for p in players}
    # Her oyuncu için pas verip vermediğini tutan sözlük
    passed = {p: False for p in players}
    current_bet = 0
    turn = starting_index
    bidding_active = True
    while bidding_active:
        # Döngüsel sırayla aktif oyuncuya geçelim.
        player = players[turn % len(players)]
        # Eğer oyuncu bu soruda pas verdiyse geç
        if player.eliminated == True:
            turn += 1
            continue
        elif passed[player]:
            turn += 1
            continue
        elif (len(players) - list(passed.values()).count(True) - sum(1 for p in players if p.eliminated)) == 1:
            bet = player.score
            current_bets[player] = bet
            current_bet = max(current_bet, bet) 
            player.score -= current_bets[player]
            print(f"{player.name} restleşti. Elindeki {current_bets[player]} puanı soruya yatırdı.")
            return current_bets, passed
        elif current_bets[player] == player.score:
            print(f"{player.name} oyuncu restleşmişti.")
            turn += 1
            continue
        else:
            if player.is_human:
                if player.score == 0:
                    print(f"{player.name} oyuncu elenmişti.")
                    turn += 1
                    player.eliminated = True
                    continue
                elif (len(players) - list(passed.values()).count(True) - sum(1 for p in players if p.eliminated)) == 1:
                    bet = player.score
                    current_bets[player] = bet
                    current_bet = max(current_bet, bet) 
                    print(f"{player.name} restleşti. Elindeki {player.score} puanı soruya yatırdı.")
                    return current_bets, passed
                else:
                    print(f"\n[Konu Aşaması] {player.name}'in sırası. Mevcut bahis: {current_bet if current_bet > 0 else 'yok'}")
                    print("Seçenekler:")
                    print("1) Mevcut Bahisle Devam:")
                    print("2) Bahis artır (minimum " + (f"{current_bet}" if current_bet > 0 else "1000") + ")")
                    print("3) Pas (bahis turuna katılmıyorsunuz; pas hakkınızdan 1 düşer)")
                    print("4) Restleşiyorum (tüm puanınızı yatırırsınız)")
                    decision = input("Seçiminizi yapınız (1/2/3/4): ")
                    
                    
                    if decision == "1":
                        if current_bet >= player.score: #restleşme
                            bet = player.score
                            print(f"{player.name} restleşti. Elindeki {player.score} puanı soruya yatırdı.")
                        else:
                            bet = current_bet
                            print(f"{player.name} \"Görüyorum\" dedi: {bet}")



                    elif decision == "2":
                        if current_bet == 0: # ilk bahis burada yapılıyor
                            if player.score == 1000:
                                bet = 1000
                            else:
                                try:
                                    bet = int(input("Bahis miktarını giriniz (1000'in katı): "))
                                except:
                                    print("Geçersiz giriş, minimum bahis yapılıyor.")
                                    bet = current_bet if current_bet > 0 else 1000
                                min_bet = current_bet if current_bet > 0 else 1000
                                if bet < min_bet or bet % 1000 != 0 or bet > player.score:
                                    print("Geçersiz bahis. Otomatik olarak minimum bahis yapılıyor.")
                                    bet = min_bet
                                # Eğer ilk defa bahis yapıyorsa; değilse artırılmış tutarın farkını kasadan düşürün.
                                print(f"{player.name}, {bet} puanla açılış yapıyor.")
                        elif player.score != 1000:
                            try:
                                bet = int(input("Bahis miktarını giriniz (1000'in katı): "))
                            except:
                                print("Geçersiz giriş, minimum bahis yapılıyor.")
                                bet = current_bet if current_bet > 0 else 1000
                            min_bet = current_bet if current_bet > 0 else 1000
                            if bet < min_bet or bet % 1000 != 0 or bet > player.score:
                                print("Geçersiz bahis. Otomatik olarak minimum bahis yapılıyor.")
                                bet = min_bet
                            if bet == player.score:
                                print(f"{player.name} restleşti. Elindeki {player.score} puanı soruya yatırdı.")
                                
                            else:
                                print(f"{player.name}, sorunun değerini {bet} puana artırıyor.")
                        
                    
                    elif decision == "3":
                        passed[player] = True
                        player.passes_remaining -= 1
                        current_bets[player] = 0
                        bet = 0
                        print(f"{player.name} pas dedi. Kalan pas hakkı: {player.passes_remaining}")
                       
                    elif decision == "4":
                        bet = player.score
                        print(f"{player.name} restleşti. Elindeki {player.score} puanı soruya yatırdı.")
                        
                    else:
                        print("Geçersiz seçim, pas olarak değerlendiriliyor.")
                        bet = 0
                        passed[player] = True
                        player.passes_remaining -= 1
                        

                    current_bets[player] = bet
                    current_bet = max(current_bet, bet)
                   
            else:
                if player.score == 0:
                    print(f"{player.name} oyuncu elenmişti.")
                    turn += 1
                    player.eliminated = True
                    continue
                elif (len(players) - list(passed.values()).count(True) - sum(1 for p in players if p.eliminated)) == 1:
                    bet = player.score
                    current_bets[player] = bet
                    current_bet = max(current_bet, bet) 
                    print(f"{player.name} restleşti. Elindeki {player.score} puanı soruya yatırdı.")
                    return current_bets, passed
                else:
                    
                    #oran kontrol edilecek
                    if round_label == "1. Tur":
                        oran_konupas = 100/771
                        oran_konurest = 23/771
                        oran_konufahis = 31/771
                        oran_konubahis = 114/771
                    elif round_label == "2. Tur":
                        oran_konupas = 17/172
                        oran_konurest = 15/172
                        oran_konufahis = 10/172
                        oran_konubahis = 18/172
                    elif round_label == "Final":
                        oran_konupas = 1/42
                        oran_konurest = 1/42
                        oran_konufahis = 0.01/42
                        oran_konubahis = 2/42
                    else:
                        oran_konupas = 118/985
                        oran_konurest = 39/985
                        oran_konufahis = 41/985
                        oran_konubahis = 134/985
                    if random.random() < oran_konupas and player.passes_remaining > 0 and (len(players) - list(passed.values()).count(True) - sum(1 for p in players if p.eliminated)) != 2: #KONU pas seçeneği
                        passed[player] = True
                        player.passes_remaining -= 1
                        current_bets[player] = 0
                        bet = 0
                        #player.score += current_bets[player]
                        print(f"{player.name} pas dedi. Kalan pas hakkı: {player.passes_remaining}")
                    else:
                        
                        #oran kontrol edilecek
                        if random.random() < oran_konurest or current_bet >= player.score: #KONU restleşme
                            bet = player.score
                            print(f"{player.name} restleşti. Elindeki {player.score} puanı soruya yatırdı.")
                        else:
                            if current_bet == 0: # ilk bahis burada yapılıyor
                                if player.score == 1000:
                                    bet = 1000
                                else:
                                    if random.random() < oran_konufahis or (player.score - current_bet)/2 < 2000: #KONU FAHİŞ
                                        bet = random.choice(list(range(1000, player.score + 1, 1000)))
                                    elif random.random() < (1 - oran_konufahis/oran_konubahis) and player.score >= 8000:
                                        bet = random.choice(list(range(1000, 8001, 1000)))
                                    else:
                                        bet = random.choice(list(range(1000, int(player.score/2) + 1, 1000)))
                                print(f"{player.name}, {bet} puanla açılış yapıyor.")
                            #oran kontrol edilecek
                            elif random.random() < oran_konubahis: #KONU bahis artırma
                                if random.random() < oran_konufahis or (player.score - current_bet)/2 < 2000:#KONU FAHİŞ
                                    bet = current_bet + random.choice(list(range(1000, (player.score + 1 - current_bet), 1000)))
                                else:
                                    bet = current_bet + random.choice(list(range(1000, int((player.score - current_bet)/2) + 1, 1000)))
                                if bet == player.score:
                                    print(f"{player.name} restleşti. Elindeki {player.score} puanı soruya yatırdı.")
                                else:
                                    print(f"{player.name}, sorunun değerini {bet} puana artırıyor.")
                            else:
                                bet = current_bet
                                print(f"{player.name} \"Görüyorum\" dedi: {bet}")
                    current_bets[player] = bet
                    current_bet = max(current_bet, bet)        


            # Simülasyon için bilgisayar oyuncusunun tercihi
            # Simülasyon için bilgisayar oyuncusunun tercihi
            # Simülasyon için bilgisayar oyuncusunun tercihi
            # Simülasyon için bilgisayar oyuncusunun tercihi
            # Simülasyon için bilgisayar oyuncusunun tercihi
        
        # Konsensüse bak: aktif (pas vermemiş) tüm oyuncular aynı bahis yaptı mı?
        all_consensus = True
        for p in players:
            if not passed[p]:
                    if not p.eliminated:
                        if current_bets[p] != current_bet:
                            if p.score == 0 or p.score == current_bets[p]:
                                pass
                            else:
                                all_consensus = False
                            #if list(passed.values()).count(False) == 1:
                            #    print("1 kaldı")
                                break
        if all_consensus:
            bidding_active = False
            for p in players:
                if not p.eliminated:
                    if not passed[p]:
                        p.score -= current_bets[p]
                        print(f"{p} bahis yaptı: {current_bets[p]}.")
                    else:
                        print(f"{p} pas geçti.")
            
        turn += 1

    return current_bets, passed

def soru_bidding(players, starting_index, konu_bets, konu_passed, round_label,sorusayi):
    """
    Soru aşamasındaki bahis süreci.
    Konu aşamasında belirlenen bahis üzerinden başlanır; oyuncular "Mevcut bahisle devam", 
    bahis artırma, pas veya "Restleşiyorum" seçeneğini tercih ederler.
    """
    current_bets = konu_bets.copy()  # Konu aşamasında yatırılan bahisler başlangıç değeri
    passed = konu_passed
    current_bet = max([b for b in konu_bets.values() if b is not None], default=0)
    turn = starting_index
    bidding_active = True
    new_bet = current_bet
    dongu = 0
    hamle_yapti = True
    for p in players:
        if p.is_human and not passed[p] and not p.eliminated:
            hamle_yapti = False
            
    while bidding_active:
        player = players[turn % len(players)]
        if passed[player]:
            dongu -= 1
            pass
        elif player.eliminated == True:
            dongu -= 1
            pass
        elif (len(players) - list(passed.values()).count(True) - sum(1 for p in players if p.eliminated)) == 1:
            if player.score == 0:
                print(f"{player.name} konu aşamasında restleşmişti. Elindeki {konu_bets[player]} puanı soruya yatırdı.")
                new_bet = konu_bets[player]
                current_bets[player] = new_bet
                current_bet = max(current_bet, new_bet) 
                return current_bets, passed
            else:
                new_bet = player.score + konu_bets[player]
                current_bets[player] = new_bet
                player.score = 0
                print(f"{player.name} restleşti. Elindeki {current_bets[player]} puanı soruya yatırdı.")
                return current_bets, passed
        elif current_bets[player] == player.score + konu_bets[player]:
            print(f"{player.name} oyuncu restleşmişti.")      
            dongu -= 1
        else:

            if player.is_human:
                hamle_yapti = True
                if player.score == 0:
                    print(f"{player.name} oyuncu elenmişti.")
                    turn += 1
                    player.eliminated = True
                    continue
                elif (len(players) - list(passed.values()).count(True) - sum(1 for p in players if p.eliminated)) == 1:
                    bet = player.score
                    current_bets[player] = bet
                    current_bet = max(current_bet, bet) 
                    print(f"{player.name} restleşti. Elindeki {player.score} puanı soruya yatırdı.")
                    return current_bets, passed
                else:
                    print(f"\n[Soru Aşaması] {player.name}'in sırası. Mevcut bahis: {current_bet if current_bet > 0 else 'yok'}")
                    print("Seçenekler:")
                    print("1) Mevcut Bahisle Devam:")
                    print("2) Bahis artır (minimum " + (f"{current_bet}" if current_bet > 0 else "1000") + ")")
                    print("3) Pas (bahis turuna katılmıyorsunuz; pas hakkınızdan 1 düşer)")
                    print("4) Restleşiyorum (tüm puanınızı yatırırsınız)")
                    decision = input("Seçiminizi yapınız (1/2/3/4): ")
                    
                    
                    if decision == "1":
                        bet = current_bet
                        print(f"{player.name} \"Görüyorum\" dedi: {bet}")



                    elif decision == "2":
                        try:
                            bet = int(input("Bahis miktarını giriniz (1000'in katı): "))
                        except:
                            print("Geçersiz giriş, minimum bahis yapılıyor.")
                            bet = current_bet if current_bet > 0 else 1000
                        min_bet = current_bet if current_bet > 0 else 1000
                        if bet < min_bet or bet % 1000 != 0 or bet > player.score:
                            print("Geçersiz bahis. Otomatik olarak minimum bahis yapılıyor.")
                            bet = min_bet
                        if bet == player.score:
                            print(f"{player.name} restleşti. Elindeki {player.score} puanı soruya yatırdı.")
                        else:
                            print(f"{player.name}, sorunun değerini {bet} puana artırıyor.")
                        
                    
                    elif decision == "3":
                        passed[player] = True
                        player.passes_remaining -= 1
                        current_bets[player] = 0
                        bet = 0
                        print(f"{player.name} pas dedi. Kalan pas hakkı: {player.passes_remaining}")

                    elif decision == "4":
                        bet = player.score + konu_bets[player]
                        print(f"{player.name} restleşti. Elindeki {bet} puanı soruya yatırdı.")

                    else:
                        print("Geçersiz seçim, pas olarak değerlendiriliyor.")
                        passed[player] = True
                        player.passes_remaining -= 1

                    current_bets[player] = bet
                    current_bet = max(current_bet, bet)


            
            
            else:
                # Bilgisayar oyuncuları için simülasyon

                #oran kontrol edilecek
                if round_label == "1. Tur":
                    oran_sorupas = 22/599
                    oran_sorurest = 24/599
                    oran_sorufahis = 16/599
                    oran_sorubahis = 82/599
                elif round_label == "2. Tur":
                    oran_sorupas = 11/135
                    oran_sorurest = 9/135
                    oran_sorufahis = 5/135
                    oran_sorubahis = 16/135
                elif round_label == "Final":
                    oran_sorupas = 4/42
                    oran_sorurest = 3/42
                    oran_sorufahis = 6/42
                    oran_sorubahis = 9/42
                else:
                    oran_sorupas = 37/776
                    oran_sorurest = 36/776
                    oran_sorufahis = 27/776
                    oran_sorubahis = 107/776


                if random.random() < oran_sorupas and konu_bets[player] != current_bet and player.passes_remaining > 0 and player.score > 0: #soru pas seçeneği
                    dongu -= 1
                    passed[player] = True
                    player.passes_remaining -= 1
                    current_bets[player] = 0
                    new_bet = 0
                    #player.score += current_bets[player]
                    print(f"{player.name} pas dedi. Kalan pas hakkı: {player.passes_remaining}")

                else:
                    if player.score == 0:
                        print(f"{player.name} konu aşamasında restleşmişti. Elindeki {current_bets[player]} puanı soruya yatırdı.")
                        new_bet = current_bets[player]
                    elif (random.random() < oran_sorurest and sorusayi>5) or current_bet >= player.score + konu_bets[player]: #soru restleşme
                        new_bet = player.score + konu_bets[player]
                        dongu += 1
                        print(f"{player.name} restleşti. Elindeki {new_bet} puanı soruya yatırdı.")
                        current_bets[player] = new_bet
                        current_bet = max(current_bet, new_bet)
                    #oran kontrol edilecek
                    elif random.random() < oran_sorubahis: #soru bahis artırma
                        if random.random() < oran_sorufahis or (player.score - current_bet + konu_bets[player])/2 < 2000: #soru FAHİŞ artırma
                            new_bet = current_bet + random.choice(list(range(1000, player.score - current_bet + konu_bets[player] + 1, 1000)))
                        else:
                            new_bet = current_bet + random.choice(list(range(1000, int((player.score - current_bet + konu_bets[player])/2) + 1, 1000)))
                        dongu += 1
                        current_bets[player] = new_bet
                        current_bet = max(current_bet, new_bet)
                        if new_bet == player.score + current_bets[player]:
                            print(f"{player.name} restleşti. Elindeki {new_bet} puanı soruya yatırdı.")
                        else:
                            print(f"{player.name}, sorunun değerini {new_bet} puana artırıyor.")
                    else: # aynı bahiste kalma
                        new_bet = current_bet
                        print(f"{player.name} \"Görüyorum\" dedi: {new_bet}")
                        current_bets[player] = new_bet
                        current_bet = max(current_bet, new_bet)
                

        # Konsensüse bak
        dongu += 1
        all_consensus = True
        for p in players:
            if not passed[p]:
                if not p.eliminated:
                    if p.score == 0 or (p.score - current_bets[p] + konu_bets[p]) == 0:
                        pass
                    else:
                        if current_bets[p] != current_bet:
                            dongu -= 1
                            all_consensus = False
                            #if list(passed.values()).count(False) == 1:
                            #    print("1 kaldı")

                            break
        #dongu == list(passed.values()).count(False) and
        if dongu > list(passed.values()).count(False):
            if all_consensus == True:
                pass
            else:           
                dongu -= list(passed.values()).count(False)

        if all_consensus and  (len(players) - list(passed.values()).count(True) - sum(1 for p in players if p.eliminated)) == (dongu):
            bidding_active = False
            for p in players:
                if not p.eliminated:
                    if not passed[p]:
                        p.score = p.score - current_bets[p] + konu_bets[p]
                        print(f"{p} bahis yaptı: {current_bets[p]}.")
                    else:
                        print(f"{p} pas geçti.")
        elif all_consensus and turn >= len(players) and hamle_yapti:
            bidding_active = False
            for p in players:
                if not p.eliminated:
                    if not passed[p]:
                        p.score = p.score - current_bets[p] + konu_bets[p]
                        print(f"{p} bahis yaptı: {current_bets[p]}.")
                    else:
                        print(f"{p} pas geçti.")
        turn += 1

    return current_bets, passed

# ---------------- Soru Sorma ve Değerlendirme ----------------

def ask_question_phase(players, question, starting_index, round_label, sorusayi=0):
    print("\n======================")
    print(f"{sorusayi}. Soru - Konu: {question['topic']}")
    # Konu aşaması

    konu_bets, konu_passed = konu_bidding(players, starting_index, round_label)
    # Soru metnini açıyoruz.
    print("\n======================")
    print(f"{sorusayi}. Soru: {question['question']}")
    # Soru aşaması
    if (len(players) - list(konu_passed.values()).count(True) - sum(1 for p in players if p.eliminated)) == 1:
        for p in players:
            if not konu_passed[p] and not p.eliminated and p.score != 0:
                bet = p.score
                konu_bets[p] = bet 
                p.score -= konu_bets[p]
                print(f"{p.name} restleşti. Elindeki {konu_bets[p]} puanı soruya yatırdı.")
        soru_bets = konu_bets.copy()
        soru_passed = konu_passed.copy()
        print("Tek yarışmacı kaldığı için tüm puanını soruya yatırdı.")
    else:
        soru_bets, soru_passed = soru_bidding(players, starting_index, konu_bets, konu_passed, round_label,sorusayi)
    
    # Cevap alma (20 saniye kısıtlaması demo için basit input şeklinde uygulanıyor)
    results = {}
    print("\n======================")
    for p in players:
        if konu_passed.get(p, False) or soru_passed.get(p, False):
            if konu_passed.get(p, False):
                results[p] = "pas"
                pas_yeri = "konu"
            elif soru_passed.get(p, False):
                results[p] = "pas"
                pas_yeri = "soru"
        elif p.eliminated:
            results[p] = "elenme"
            soru_bets[p] = 0
        else:
            
            
            if p.is_human:

                print(f"\n{question["question"]}")
                if len(question['question']) > 50:
                    time.sleep(8)
                elif len(question['question']) > 40:
                    time.sleep(6)
                elif len(question['question']) > 30:
                    time.sleep(4)
                elif len(question['question']) > 20:
                    time.sleep(3)
                else:
                    time.sleep(2)
                print(f"\nA) {question["choices"][0]}")
                time.sleep(1)
                print(f"\nB) {question["choices"][1]}")
                time.sleep(1)
                print(f"\nC) {question["choices"][2]}")
                time.sleep(1)
                print(f"\nD) {question["choices"][3]}")
                time.sleep(1)
                print("\n10 saniyeniz var")
                try:
                    results[p] = inputimeout(prompt="\nCevabı seçiniz (A/B/C/D): ", timeout=10)
                except:
                    results[p] = "yanlış"

            else:
                # Simülasyon: % doğruluk oranıyla doğru cevabı veriyorlar
                #oran kontrol edilecek
                if round_label == "1. Tur":
                    orandogruyanlis = 191/499
                elif round_label == "2. Tur":
                    orandogruyanlis = 53/119
                elif round_label == "Final":
                    orandogruyanlis = 9/33
                else:
                    orandogruyanlis = 253/651
                results[p] = question["answer"] if random.random() < orandogruyanlis else "yanlış" #tur doğru cevaplama
    
    print(f"\nDoğru Cevap: {question["answer"]}")
    # Sonuçların değerlendirilmesi
    for p in players:
        if results[p] == "pas":
            if pas_yeri == "konu":
                print(f"{p.name} pas geçti.")
            elif pas_yeri == "soru":
                print(f"{p.name} pas geçti. Konu açılınca yatırdığı bahis kaybedildi.")
        elif results[p] == "elenme":
            pass
        else:
            if p.is_human:
                if (len(players) - list(soru_passed.values()).count(True) - sum(1 for p in players if p.eliminated)) == 1:
                    print(f"{p.name} yanlış cevap verdi. Ancak tek cevaplayan olduğu için doğru kabul edildi. {soru_bets[p]*2} puan kazandı.")
                    p.score = soru_bets[p] * 2
                else:
                    results[p].strip().lower()
                    bet = soru_bets[p]
                    if results[p].strip().lower() == "a":
                        if question["choices"][0].strip().lower() == question["answer"].strip().lower():
                            p.score += bet * 2
                            print(f"{p.name} doğru cevap verdi! {bet*2} puan kazandı.")
                        else:
                            print(f"{p.name} yanlış cevap verdi. {bet} puan kaybedildi.")
                    elif results[p].strip().lower() == "b":
                        if question["choices"][1].strip().lower() == question["answer"].strip().lower():
                            p.score += bet * 2
                            print(f"{p.name} doğru cevap verdi! {bet*2} puan kazandı.")
                        else:
                            print(f"{p.name} yanlış cevap verdi. {bet} puan kaybedildi.")
                    elif results[p].strip().lower() == "c":
                        if question["choices"][2].strip().lower() == question["answer"].strip().lower():
                            p.score += bet * 2
                            print(f"{p.name} doğru cevap verdi! {bet*2} puan kazandı.")
                        else:
                            print(f"{p.name} yanlış cevap verdi. {bet} puan kaybedildi.")
                    elif results[p].strip().lower() == "d":
                        if question["choices"][3].strip().lower() == question["answer"].strip().lower():
                            p.score += bet * 2
                            print(f"{p.name} doğru cevap verdi! {bet*2} puan kazandı.")
                        else:
                            print(f"{p.name} yanlış cevap verdi. {bet} puan kaybedildi.")
                    else:
                        print(f"{p.name} yanlış cevap verdi. {bet} puan kaybedildi.")

            elif results[p].strip().lower() == question["answer"].strip().lower():
                # Doğru cevap: yatırılan bahsin iki katı ekleniyor.
                bet = soru_bets[p]
                p.score += bet * 2
                print(f"{p.name} doğru cevap verdi! {bet*2} puan kazandı.")
            else:
                bet = soru_bets[p]
                if (len(players) - list(soru_passed.values()).count(True) - sum(1 for p in players if p.eliminated)) == 1:
                    print(f"{p.name} yanlış cevap verdi. Ancak tek cevaplayan olduğu için doğru kabul edildi. {bet*2} puan kazandı.")
                    p.score += bet * 2
                else:
                    print(f"{p.name} yanlış cevap verdi.{bet} puan kaybedildi.")
                # "Restleşiyorum" seçeneğiyle tüm puanını yatıran yanlış yaparsa eleniyor.

    for p in players:
        if soru_bets[p] > 0 and p.score == 0:
            p.eliminated = True
            print(f"{p.name} elendi!")
    print("\nSoru Sonrası Oyuncu Durumları:")
    for p in players:
        print(f"{p.name}: {p.score} puan, {p.passes_remaining} pas hakkı")
    print("======================\n")
    return

# ---------------- İlk Aşama (40 Dakika Simülasyonu) ----------------

def first_phase_round(players, round_label, num_questions=12, starting_index=0):
    """
    Her grup için 40 dakikalık (demo olarak sabit soru sayısı) aşama.
    Oyuncular sırasıyla sorulara giriyor; 40 dakika sonunda en yüksek puanlı oyuncu bu aşamayı kazanıyor.
    """
    current_index = starting_index
    # Turnuvada soru tekrarı olmaması için havuzdan rastgele sorular seçiliyor.
    global soruhavuzu
    soruhavuzu = question_poolend.copy()
    questions = random.sample(soruhavuzu, num_questions)
    for item in questions:
        soruhavuzu.remove(item)
    sorusayi = 0
    for q in questions:
        # Eğer oyunda sadece 1 oyuncu kaldıysa etap otomatik sona erer.
        if sum(1 for p in players if not p.eliminated) == 1:
            print("Sadece bir oyuncu kaldı, etap sona erdi.")
            break
        elif sum(1 for p in players if not p.eliminated) < 1:
            print("Herkes elendi.")
            break
        else:
            sorusayi += 1
            oyuncu_sayisi = (len(players) - sum(1 for p in players if p.eliminated))
            elenen = sum(1 for p in players if p.eliminated)
            ask_question_phase(players, q, current_index, round_label, sorusayi)
            if (len(players) - sum(1 for p in players if p.eliminated)) == 0:
                pass
            else:
                if oyuncu_sayisi == (len(players) - sum(1 for p in players if p.eliminated)) or elenen == 0:
                    current_index = (current_index + 1) % (len(players) - sum(1 for p in players if p.eliminated))
                else:
                    current_index = (current_index + 1) % (len(players) - oyuncu_sayisi)
    # İlk aşama sonunda, elenmemiş oyuncular arasından en yüksek puanı olan seçilir.
    remaining = [p for p in players if not p.eliminated]
    for p in players:
        p. passes_remaining = 3
    if not remaining:
        return None
    winner = max(remaining, key=lambda x: x.score)
    print(f"\nİlk aşama tamamlandı. Grup kazananı: {winner.name} ({winner.score} puan)")
    return winner

# ---------------- İkinci Aşama (Bonus Round) ----------------

def second_phase_bonus(player, round_label, num_questions=5):
    """
    Bonus aşamada 10 soru sorulur. Her doğru cevap +10000, yanlış cevap -10000 puan getirir.
    3 yanlış yapıldığında bonus aşama sona erer.
    """
    print(f"\n{player.name} için İkinci Etap (Bonus Round) başlıyor.")
    wrong_count = 0
    sayac = 0
    
    questions = random.sample(soruhavuzu, num_questions)
    for q in questions:
        sayac += 1
        if wrong_count >= 3:
            print("3 yanlış yapıldı, bonus etap sona erdi.")
            break
        if player.score <= 0:
            print(f"{player.name} elendi.")
            player.eliminated = True
        elif player.score <= 10000:
            break
        print(f"\n{sayac}. Bonus Soru: {q['question']}")

        if player.is_human:
            if len(q['question']) > 50:
                time.sleep(8)
            elif len(q['question']) > 40:
                time.sleep(6)
            elif len(q['question']) > 30:
                time.sleep(4)
            elif len(q['question']) > 20:
                time.sleep(3)
            else:
                time.sleep(2)
            print(f"\nA) {q["choices"][0]}")
            time.sleep(4)
            print(f"\nB) {q["choices"][1]}")
            time.sleep(4)
            print(f"\nC) {q["choices"][2]}")
            time.sleep(4)
            print(f"\nD) {q["choices"][3]}")
            time.sleep(1)
            print("\n10 saniyeniz var")
            try:
                answer = inputimeout(prompt="\nCevabı seçiniz (A/B/C/D): ", timeout=10)
            except:
                answer = "yanlış"
        else:
            #oran kontrol edilecek
            if round_label == "1. Tur":
                orandy = 48/95
            elif round_label == "2. Tur":
                orandy = 11/24
            else:
                orandy = 59/119
            answer = q["answer"] if random.random() < orandy else "yanlış"
            print(f"{player.name} cevabı: {answer}")


        
        if player.is_human:
            answer.strip().lower()
            if answer.strip().lower() == "a":
                if q["choices"][0].strip().lower() == q["answer"].strip().lower():
                    player.score += 10000
                    print("Doğru! +10000 puan.")
                else:
                    if player.score <= 10000:
                        player.score -= player.score
                        print(f"Yanlış! -{player.score} puan.")
                        print(f"Sorunun cevabı: {q["answer"]}")
                        wrong_count += 1
                        print(f"{player.name} elendi.")
                        player.eliminated = True
                    else:
                        player.score -= 10000
                        wrong_count += 1
                        print("Yanlış! -10000 puan.")
                        print(f"Sorunun cevabı: {q["answer"]}")
            elif answer.strip().lower() == "b":
                if q["choices"][1].strip().lower() == q["answer"].strip().lower():
                    player.score += 10000
                    print("Doğru! +10000 puan.")
                else:
                    if player.score <= 10000:
                        player.score -= player.score
                        print(f"Yanlış! -{player.score} puan.")
                        print(f"Sorunun cevabı: {q["answer"]}")
                        wrong_count += 1
                        print(f"{player.name} elendi.")
                        player.eliminated = True
                    else:
                        player.score -= 10000
                        wrong_count += 1
                        print("Yanlış! -10000 puan.")
                        print(f"Sorunun cevabı: {q["answer"]}")
            elif answer.strip().lower() == "c":
                if q["choices"][2].strip().lower() == q["answer"].strip().lower():
                    player.score += 10000
                    print("Doğru! +10000 puan.")
                else:
                    if player.score <= 10000:
                        player.score -= player.score
                        print(f"Yanlış! -{player.score} puan.")
                        print(f"Sorunun cevabı: {q["answer"]}")
                        wrong_count += 1
                        print(f"{player.name} elendi.")
                        player.eliminated = True
                    else:
                        player.score -= 10000
                        wrong_count += 1
                        print("Yanlış! -10000 puan.")
                        print(f"Sorunun cevabı: {q["answer"]}")
            elif answer.strip().lower() == "d":
                if q["choices"][3].strip().lower() == q["answer"].strip().lower():
                    player.score += 10000
                    print("Doğru! +10000 puan.")
                else:
                    if player.score <= 10000:
                        player.score -= player.score
                        print(f"Yanlış! -{player.score} puan.")
                        print(f"Sorunun cevabı: {q["answer"]}")
                        wrong_count += 1
                        print(f"{player.name} elendi.")
                        player.eliminated = True
                    else:
                        player.score -= 10000
                        wrong_count += 1
                        print("Yanlış! -10000 puan.")
                        print(f"Sorunun cevabı: {q["answer"]}")
            else:
                if player.score <= 10000:
                    player.score -= player.score
                    print(f"Yanlış! -{player.score} puan.")
                    print(f"Sorunun cevabı: {q["answer"]}")
                    wrong_count += 1
                    print(f"{player.name} elendi.")
                    player.eliminated = True
                else:
                    player.score -= 10000
                    wrong_count += 1
                    print("Yanlış! -10000 puan.")
                    print(f"Sorunun cevabı: {q["answer"]}")

        else:
            if answer.strip().lower() == q["answer"].strip().lower():
                player.score += 10000
                print("Doğru! +10000 puan.")
            else:
                if player.score <= 10000:
                    player.score -= player.score
                    print(f"Yanlış! -{player.score} puan.")
                    print(f"Sorunun cevabı: {q["answer"]}")
                    wrong_count += 1
                    print(f"{player.name} elendi.")
                    player.eliminated = True
                else:
                    player.score -= 10000
                    wrong_count += 1
                    print("Yanlış! -10000 puan.")
                    print(f"Sorunun cevabı: {q["answer"]}")
    print(f"\nBonus etap tamamlandı. {player.name}'in toplam puanı: {player.score}")
    return player

# ---------------- Turnuva Turunun Gerçekleştirilmesi ----------------

def tournament_round(groups, round_label):
    """
    Belirtilen turda her grup için:
      - İlk aşama (konu/soru aşaması) çalıştırılır.
      - Aşama kazananı bonus (ikinci) tura geçer.
    Döngü sonunda her gruptan bir kazanan elde edilir.
    """
    print(f"\n=== {round_label} Başlıyor ===")
    winners = []
    for group_name, group_players in groups.items():
        print(f"\nGrup {group_name} başlıyor.")
        for p in group_players:
            print(f"{p.name}: {p.score} puan, {p.passes_remaining} pas hakkı")
        winner = first_phase_round(group_players, round_label, num_questions=12, starting_index=0)
        if winner:
            if round_label == "Final":
                winners.append(winner)
            else:
                print(f"Grup {group_name} kazananı bonus tura geçiyor: {winner.name}")
                bonus_winner = second_phase_bonus(winner, round_label, num_questions=10)
                winners.append(bonus_winner)
        else:
            print(f"Grup {group_name} için kazanan belirlenemedi.")
    return winners

# ---------------- Turnuva Yönetimi ----------------




def run_tournament():
    
    print(find_duplicate_ques(question_poolend))
    """
    Turnuva üç turdan oluşur:
      - 1. Tur: 16 grup (a-p), her gruptan 1 kazanan.
      - 2. Tur: 4 grup (q, r, s, t), her gruptan 1 kazanan.
      - Final: 1 grup (4 oyuncu) → turnuva kazananı.
    """
    # 1. Tur: 16 grup
    group_names = list("abcdefghijklmnop")
    groups = {}
    human_assigned = False
    for name in group_names:
        group_players = []
        for i in range(4):
            # Gerçek kullanıcıyı rastgele bir gruba atıyoruz (ilk atanmamışsa % olasılıkla).
            #oran kontrol edilecek
            if not human_assigned and random.random() < 0.01:
                p = Player(f"{name.upper()}_Oyuncu", is_human=True)
                human_assigned = True
            else:
                p = Player(f"{name.upper()}_Yarışmacı_{i+1}")
            group_players.append(p)
        groups[name] = group_players

    print("1. Tur başlıyor...")
    round_label="1. Tur"
    round1_winners = tournament_round(groups, round_label)

    # 2. Tur: 16 kazanan 4 gruba dağıtılır (q, r, s, t)
    round2_groups = {}
    group_labels = list("qrst")
    for i, label in enumerate(group_labels):
        round2_groups[label] = round1_winners[i*4:(i+1)*4]
    print("\n2. Tur başlıyor...")
    round_label="2. Tur"
    round2_winners = tournament_round(round2_groups, round_label)

    # Final: 4 kazanan finalde karşı karşıya gelir.
    final_group = {"final": round2_winners}
    print("\nFinal Turu başlıyor...")
    round_label="Final"
    final_winner_list = tournament_round(final_group, round_label)
    if final_winner_list:
        final_winner = final_winner_list[0]
        print(f"\nTüm turnuva kazananı: {final_winner.name} ({final_winner.score} puan)!")
    else:
        print("Finalde kazanan belirlenemedi.")

if __name__ == "__main__":
    for _ in range(1):
        run_tournament()

    