local Carta = {}

function Carta.new(value, naipe)
    local carta = {}

    carta.value = value
    carta.naipe = naipe

    return carta
end

function Carta:nomeValor()
    local nomes = {[11]="J", [12]="Q", [13]="K", [14]="A"}
    return nomes[self.valor] or tostring(self.valor)
end

function Carta:__tostring()
    return self:nomeValor() .. self.naipe.simbolo
end

function Carta:mesmoNaipe(outraCarta)
    return self.naipe == outraCarta.naipe
end

return Carta