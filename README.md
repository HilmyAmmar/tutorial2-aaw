## Assignment 2: Aplikasi Arsitekrur Web
## Nama     : Hilmy Ammar Darmawan
## NPM      : 2206081736

## Demonstrasi Pengiriman dan Pemrosesan Event secara Real-time
![Demonstrasi Pengujian](demonstrasi.png)
Berdasarkan screenshot pengujian di atas, simulasi sistem event-driven menggunakan RabbitMQ berjalan dengan alur sebagai berikut:
1. Pengiriman Event (Producer): Script publisher.py bertindak sebagai sensor IoT yang meng-generate data kecepatan angin (angka random 10-100) setiap 5 detik. Data ini dipublikasikan (publish) sebagai event atau pesan ke dalam RabbitMQ.
2. Penyimpanan dalam Queue: Pesan tersebut diterima oleh RabbitMQ dan disimpan ke dalam antrean (queue) yang telah dideklarasikan dengan nama wind_sensor. Pesan ini akan berada di dalam queue menunggu untuk diambil.
3. Pemrosesan oleh Consumer: Di terminal sebelahnya, script consume.py bertindak sebagai sistem pemonitor yang terus mendengarkan (berlangganan) ke queue wind_sensor. Sesaat setelah pesan masuk ke queue, Consumer langsung menarik pesan tersebut secara real-time, mengevaluasi nilainya, dan mencetak peringatan yang sesuai (SAFE, WARNING, atau DANGER).

## Asynchronous vs Request-Response
Sistem yang dibangun ini menerapkan Event-Driven Architecture (EDA) dengan mekanisme komunikasi Asynchronous. Berikut adalah penjelasan cara kerjanya dan perbedaannya dengan pendekatan request-response biasa:
1. Mekanisme Komunikasi Asynchronous (Event-Driven): Dalam sistem ini, Producer dan Consumer tidak saling berkomunikasi secara langsung, melainkan dihubungkan oleh message broker (RabbitMQ). Saat Producer mengirim data kecepatan angin, ia hanya menyerahkan data tersebut ke RabbitMQ dan bisa langsung lanjut bekerja menghasilkan data berikutnya tanpa harus menunggu balasan dari Consumer. Kedua komponen ini bersifat loosely coupled (tidak saling bergantung secara ketat). Jika program Consumer tiba-tiba mati, Producer tidak akan error; pesan akan tetap aman tersimpan di dalam queue RabbitMQ dan akan diproses ketika Consumer kembali menyala.
2. Perbedaan dengan Request-Response secara synchronous: Jika sistem ini dibangun menggunakan request-response standar (seperti memanggil REST API), sifatnya adalah blocking. Artinya, saat Producer mengirim data angin ke Consumer, Producer harus menunggu hingga Consumer selesai memproses data dan mengirimkan balasan HTTP (misalnya 200 OK). Jika Consumer sedang sibuk, lambat, atau down, maka Producer akan ikut terhenti (freeze), menumpuk beban server, atau bahkan mengalami timeout error.

## Penggunaan AI
Dalam pengerjaan tugas ini, saya menggunakan alat berbasis Generative AI gemini untuk melakukan diskusi dan brainstorming dalam mencari ide sistem yang tepat. Pada akhirnya, saya memilih untuk membangun sistem simulasi sensor angin.

## Asumsi Implementasi
* Data kecepatan angin dihasilkan menggunakan angka acak antara 10-100 km/jam.
* Pesan dikirim dalam format teks string biasa agar pengiriman lebih cepat dan ringan.
* Menggunakan kredensial RabbitMQ lokal dengan username `hilmy` dan password `hilmy`.