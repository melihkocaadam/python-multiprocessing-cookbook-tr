# Python Multiprocessing Cookbook (TR)

Bu repo, Medium yazımda anlattığım **`multiprocessing.Pool`** tekniklerinin
çalışan örneklerini içerir. Gerçek CPU-bound işler için paralel işlem örnekleri,
`Manager`, `Lock` kullanımı ve küçük benchmark scriptleri içerir.

İlgili yazı: [Python’da multiprocessing.Pool ile CPU-bound İşleri 10x Hızlandırmak](#)  
_(Yayınlandığında linki buraya ekleyebilirsin.)_



## Kurulum
git clone https://github.com/melihkocaadam/python-multiprocessing-cookbook-tr.git
cd python-multiprocessing-cookbook-tr
pip install -e .

veya
pip install -r requirements.txt


## Örnek Kullanımlar
*Basit Asal Sayı Sayımı
python -m mp_cookbook.primes

*Paylaşılan Sayaç Denemesi
python -m mp_cookbook.shared_counter

*Benchmark (tek çekirdek vs çok çekirdek)
python -m mp_cookbook.bench

*Örnek Çıktı
Tek çekirdek süre: 6.21s
4 çekirdekli süre: 1.74s
Hızlanma: 3.57x


## Geliştirici Notları
Python 3.10+ önerilir
Windows’ta if __name__ == "__main__": bloğu zorunludur
Manager objelerini yalnızca hafif veri paylaşımı için kullanın
Çok küçük işler → yüksek overhead → hız kaybı