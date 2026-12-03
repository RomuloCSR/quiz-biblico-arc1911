package com.romulocsr.quizbiblico

import android.annotation.SuppressLint
import android.app.Activity
import android.content.ActivityNotFoundException
import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.webkit.JavascriptInterface
import android.webkit.WebResourceRequest
import android.webkit.WebView
import android.webkit.WebViewClient

/**
 * Quiz Bíblico ARC-1911 (teste): uma tela só, com WebView que abre a tela única do quiz
 * (assets/ui/index.html, copiada de app/ui no build). Sem internet.
 * - JavaScript e DOM storage ligados (localStorage guarda o progresso, a cor e o modo).
 * - Voltar do Android: pergunta ao quiz (QuizVoltar) e só sai do app na tela inicial.
 * - Links http/https (GitHub no Sobre) abrem no navegador do celular.
 */
class MainActivity : Activity() {

    private lateinit var web: WebView

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        web = WebView(this)
        setContentView(web)

        with(web.settings) {
            javaScriptEnabled = true
            domStorageEnabled = true
            allowContentAccess = false
            setSupportZoom(false)
        }
        web.setBackgroundColor(0xFFFAF8F5.toInt())
        // Ponte para o botão "Indicar o app": o WebView não tem navigator.share,
        // então a tela chama QuizApp.compartilhar(texto) e abre o compartilhar do Android.
        web.addJavascriptInterface(Ponte(), "QuizApp")

        web.webViewClient = object : WebViewClient() {
            override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest): Boolean {
                val url = request.url
                if (url.scheme == "file") return false
                abrirFora(url)
                return true
            }
        }

        if (savedInstanceState != null) {
            web.restoreState(savedInstanceState)
        } else {
            web.loadUrl("file:///android_asset/ui/index.html")
        }
    }

    inner class Ponte {
        @JavascriptInterface
        fun compartilhar(texto: String) {
            runOnUiThread {
                val envio = Intent(Intent.ACTION_SEND).apply {
                    type = "text/plain"
                    putExtra(Intent.EXTRA_SUBJECT, "Quiz Bíblico - Passatempo Bíblico")
                    putExtra(Intent.EXTRA_TEXT, texto)
                }
                try {
                    startActivity(Intent.createChooser(envio, "Indicar o app"))
                } catch (e: ActivityNotFoundException) {
                    // Nenhum app para compartilhar: não faz nada.
                }
            }
        }
    }

    private fun abrirFora(url: Uri) {
        if (url.scheme != "http" && url.scheme != "https") return
        try {
            startActivity(Intent(Intent.ACTION_VIEW, url))
        } catch (e: ActivityNotFoundException) {
            // Sem navegador no aparelho: não faz nada.
        }
    }

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        web.saveState(outState)
    }

    @Deprecated("Activity simples: o Voltar é tratado aqui para perguntar ao quiz.")
    override fun onBackPressed() {
        web.evaluateJavascript("(window.QuizVoltar ? window.QuizVoltar() : 'sair')") { resposta ->
            if (resposta == null || resposta == "\"sair\"" || resposta == "null") finish()
        }
    }

    override fun onDestroy() {
        web.destroy()
        super.onDestroy()
    }
}
