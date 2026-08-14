local Naipe = require("naipe")
local Carta = require("carta")

local Baralho = {}

function Baralho.new()
    local baralho = {}

    baralho.cartas = {}
    baralho:preencher()

    return baralho
end

function Baralho:preencher()
    self.cartas = {}
    for _, naipe in ipairs(Naipe.todos) do
        for valor = 2, 14 do
            table.insert(self.cartas, Carta.new(naipe, valor))
        end
    end
end

function Baralho:embaralhar()
    for i = #self.cartas, 2, -1 do
        local j = math.random(i)
        self.cartas[i], self.cartas[j] = self.cartas[j], self.cartas[i]
    end
end

function Baralho:comprar()
    return table.remove(self.cartas)
end

function Baralho:quantidade()
    return #self.cartas
end

function Baralho:__tostring()
    local partes = {}
    for _, carta in ipairs(self.cartas) do
        table.insert(partes, tostring(carta))
    end
    return table.concat(partes, " ")
end