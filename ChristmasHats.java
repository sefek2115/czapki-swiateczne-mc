package dev.christmashats;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.creativetab.v1.CreativeModeTabEvents;
import net.minecraft.core.Registry;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.item.CreativeModeTabs;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.equipment.Equippable;

import java.util.List;

/**
 * Świąteczne czapki: zwykłe itemy z komponentem "equippable" na głowę, ale BEZ asset_id.
 * Dzięki temu gra nie rysuje ich jako płaskiej zbroi, tylko jako trójwymiarowy model itemu
 * na głowie (tak jak dynię) - na każdym skinie. Brak atrybutów = brak ochrony.
 */
public final class ChristmasHats implements ModInitializer {
    public static final String MOD_ID = "christmashats";

    public static Item SANTA_HAT;
    public static Item ELF_HAT;
    public static Item FROST_HAT;

    @Override
    public void onInitialize() {
        SANTA_HAT = registerHat("santa_hat");
        ELF_HAT = registerHat("elf_hat");
        FROST_HAT = registerHat("frost_hat");

        List<Item> hats = List.of(SANTA_HAT, ELF_HAT, FROST_HAT);
        CreativeModeTabEvents.modifyOutputEvent(CreativeModeTabs.TOOLS_AND_UTILITIES)
                .register(output -> hats.forEach(output::accept));
    }

    private static Item registerHat(String name) {
        ResourceKey<Item> key = ResourceKey.create(Registries.ITEM, Identifier.fromNamespaceAndPath(MOD_ID, name));
        Item.Properties properties = new Item.Properties()
                .setId(key)
                .stacksTo(1)
                .component(DataComponents.EQUIPPABLE, Equippable.builder(EquipmentSlot.HEAD).build());
        return Registry.register(BuiltInRegistries.ITEM, key, new Item(properties));
    }
}
